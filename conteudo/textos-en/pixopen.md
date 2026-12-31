# ideia
## A number in the manual becomes a requirement when it gains an owner, a reserve and a place in the design
The first pass taught you to copy the whole rule: limit, percentile, window, what counts and the version. That is the outer half. The inner half is missing. The rule says what will be measured at the bank's door. It does not say who, inside, has to deliver what.

::: definicao Translated requirement, in this lesson
A rule has been translated into a requirement when it has eight parts in writing. Four come from outside: **the text and the version**, **the complete measure**, **who measures** and **what happens if it fails**. Four are from inside: **the house target**, with its reserve and the reason for it; **the part of the design** that supports it; **the owner**; and **the signal** that warns beforehand.
:::

The definition is the lesson's. The outer part, with the choices hidden in every indicator, is the subject of [aula:metricapix]. Here the work begins where that lesson ends.

There is a reason to insist on the four inner parts. Oleksandr Kosenkov and colleagues gathered 280 studies, from 2017 to 2023, on how software teams deal with regulatory demands. In about 13.6% of them, the methods were developed with both professions taking part, those who write software and those who know the law [@kosenkov2024, p. 1]. The rest were made by one side alone. It is a map of research, and not of companies. Even so, it describes the meeting in the first pass well: the number reaches technology without the rule, and the doubt goes back to the legal team without the design.

## The manual has six families of demands, and almost everyone knows only one
Ask a team what Open Finance requires of an API. The answer tends to be "a second and a half". The API Manual, version 7.0, and the rules around it ask for a good deal more. The values are those for high frequency, the balance's category.

| Family | What is required | Where it is |
|---|---|---|
| Speed | the day's 95th percentile up to 1,500 ms | [@in615, section 5.3.2] |
| Availability | 95% in the day and 99.5% in the 90-day average | [@in615, section 5.4.2] |
| Capacity | a minimum per minute for each institution; 300 per second in total, in steps of 150 | [@in615, section 5.1] |
| Quantity | a minimum number of calls per month and per customer; 420 for balances | [@in615, section 5.2] |
| Freshness | balance up to 5 minutes behind the bank's own channels | [@res32, art. 6-A] |
| Reporting | 95% of records sent by 8 am the next day | [@in706, section 2.4] |

The families quarrel with one another. More freshness costs speed. More quantity consumes capacity. A copy of the balance buys speed and spends freshness. The first pass proposed that copy, with the time of the data on show. One piece is missing: **showing the time is mandatory and is not enough**. The rule also limits the lag. The "Line by line" section does that sum.

The manual also standardises the point of giving up: fifteen seconds, for those who provide and for those who consume [@in615, section 5.5].

## Two sets of rules meet in the same payment
A customer buys a fan from an online shop and pays "with the bank", without copying a code. There are two companies behind it. The **initiator** carries the order and never touches the money. The **account holder** is the bank where the account is [@rc1, art. 2]. That order travels through Open Finance and ends as a Pix, Brazil's instant payment.

Which rule applies? Both, in different stretches.

- **Availability.** The initiation APIs follow the Pix rules, and not the Open Finance table [@in615, section 5.4.2].
- **Speed, in the API.** The high-frequency limit of Open Finance applies, because service APIs are in that class [@in615, section 5].
- **Speed, in the payment.** The Pix Timing Manual says that payments initiated by another company are to be included in the user experience indicator. The initiator plays the part of the payer: the clock starts and stops with it [@bcbtempos, p. 11].
- **Authorisation.** The time limits of the Open Finance technical contract apply, which this lesson reads further on.

The result is a bank with two dashboards that disagree about the same payment, both of them right. The Pix team sees the stretch between banks. The Open Finance team sees the call. The customer sees the sum, on the shop's screen, and calls all of it "the Pix".

## Why oblige a bank to open its door to a rival?
It is worth understanding what the rule is trying to buy with these numbers, because that helps in reading the cases it did not foresee. There are four written aims: to innovate, to compete, to gain efficiency and to promote financial citizenship [@rc1, art. 3].

Research supports the bet, with reservations. Tania Babina and colleagues gathered policies of this kind from around the world and counted 49 countries with the main rules already adopted in 2021. After adoption, the number of investments in new financial companies rose by a third, and the money invested doubled. In the United Kingdom, small companies eligible to share data started to form more credit relationships with lenders that are not banks [@babina2024, p. 2-4].

The reservation is in the same data. Those who gained new credit were, above all, those who **already had** credit, which the authors acknowledge is at odds with the promise of inclusion [@babina2024, p. 4]. And, in their model, use for lending makes credit dearer for two people: the one who costs the lender more and the one who prefers not to share [@babina2024, abstract]. The silence of those who do not open their data starts to say something.

That gives the technical work its weight back. A slow API does not delay a dashboard. It decides whether the owner of a workshop can show a second bank that she pays her bills on time.

## Treating everyone alike is a requirement too
Three articles in the main rule have no number at all and change the design more than the 1,500 ms do.

**There can be no priority.** Access to data has to be non-discriminatory, with up-to-date data, "without priority among participants" and without time windows [@rc1, art. 42, sole paragraph].

**There can be no obstacle.** Additional authorisations, extra validation of the consent and complex access instructions are forbidden [@rc1, art. 28].

**A payment initiated outside cannot be worth less.** The account holder can neither restrict it nor discriminate against it compared with those the customer makes in its own app [@rc1, art. 29].

Translating "do not discriminate" takes work, because the breach is rarely a command. It is a queue with weights, one screen too many, a repair left for the following quarter. Whoever designs the system decides this before any director knows there was something to decide. The "Break it on purpose" section is about that point.

## What belongs to the neighbouring lessons
- The clauses of each indicator, how the percentile is worked out, the division by minutes and the general Pix index, in [aula:metricapix].
- Pix as seen by the receiving side, step by step, in [aula:pixreal]; keeping the Pix and STR environments apart, in [aula:pixstr].
- The API operations read with BIAN's verbs, in [aula:bianapi]; the message between banks, in [aula:iso20022].
- Turning a percentage into downtime, in [aula:noventanove].
- Purpose and consent in data law, in [aula:lgpd]; the person's own request, in [aula:titular].

::: limite What was read and when
The rules were read on **30 December 2026**, in the Central Bank's texts, and were listed as in force. Joint Resolution No. 1 was amended on **22 October 2026**, and the lesson uses the new wording. Banco Cais, its people and its numbers are invented. Nothing here is legal advice: the reading that binds is the one made by the responsible department of your bank.
:::

# imagine
## The school gets the two conditions right and hides who else is in the room
**Where it works.** The rule has two parts, and a good average replaces neither. The pupil who quotes only the average is answering a question nobody asked.

**Where it misleads, first point.** At school, the pupil decides whether to go to class. Banco Cais's system depends on parts it does not control: the network to the other institution, the clock of whoever consumed, accounting's closing. It is like demanding attendance from a pupil who lives in a house with three people, any of whom can lock the door.

**Where it misleads, second point.** The pupil's absence harms the pupil. Banco Cais's slow day harms whoever is on the other side: the person trying to see all their accounts together, or to ask for cheaper credit elsewhere. Those who fail and those who suffer are different people. That changes the incentive to repair.

**What it hides.** The other side is also a competitor. Imagine that the school asked a pupil to open the door every day, on time, for a rival who has come to compete for his scholarship. He would open it. The doubt is whether he would open it with the same haste as for his friends, and who would notice a difference of two seconds.

# preveja
## Six predictions from someone who read only the number
**"The rule asks for 1,500 ms. The team's target is 1,500 ms."** Take a service that stays within the limit on 90% of days, which is exactly what the rule seems to ask for. In a 30-day month, the chance of at least 27 good ones is **65%**. Over a whole year, the chance of passing in every month is half a per cent. The sum is in the next section. The rule says how many good days have to **happen**. The target has to say how likely they should be.

**"A copy of the balance solves the slowness."** It does solve the slowness. If the copy falls twenty minutes behind, the bank answers in 80 milliseconds with data the rule does not accept. The limit for balances and transactions is five minutes in relation to what appears in the bank's own channels [@res32, art. 6-A]. The speed measure will look lovely, because the timing indicator does not look at the age of the data.

**"When things get tight, we return 429 to everyone."** 429 is the code for "too many requests". The manual allows it only to those who apply limits by origin, respecting the minimums. And it does not allow a limit by origin in the consent, security and service APIs, such as payment initiation [@in615, section 5.1.1]. For a bank that has reached the limit of its own capacity there is another code, 529, and its volume has to stay below 0.5% of the day's valid requests [@in615, section 5.1.2]. One wrong code turns "I am protecting the system" into "I am in breach of the rule".

**"The time we measure on our server is the one that counts."** The value considered is the one **the consumer** reports. The provider's comes in only when the other is missing [@in615, section 5.3.2]. Between the two numbers there is a network. If the bank measures 1,450 and feels calm, the other side may be measuring 1,560.

**"The customer authorised it, so it is settled."** An authorisation has states, and they expire at different times. For data, the person has 60 minutes to confirm with their own bank [@consentimentos]. For a payment, they have **five** [@pagamentos]. A confirmation screen that takes three minutes to open gets through in one case and ruins the other.

**"Our internal limit is 1,200 ms, so we are safe."** Safe against the first condition. Ask about the worst day. A service that answers in 900 ms for 30 days and in 1,850 ms on a single one fails the month. A reserve on the average day buys nothing against one very bad day. Something else protects against that: a fallback path, a copy, a way of relieving the system on the spot. **Slack and recovery are two different expenses**, and many plans pay only for the first.

## What they have in common
All of them treat the rule as a finishing line: you cross it, and it is over. The text describes something more like a contract between strangers who never speak. Each clause exists because somebody, on the other side, needs to count on it without picking up the phone.

So the useful question in front of a number in the manual is this: **what is the other institution going to build on top of this?** With 1,500 ms, it decides how long the screen waits. With five minutes, it decides whether it can show the balance next to a pay button. With 420 calls, it decides how often to refresh. Whoever misses a number breaks a decision somebody else has already made.

# rodar
## How good does Banco Cais have to be to sleep soundly?
The month in the first pass got through with 27 good days out of 27. Nanda wants to turn that into a target. Her question is about probability: if each day has a chance $p$ of being good, what is the chance that the month passes?

The program assumes that one day does not influence another. It adds up the chances of 27, 28, 29 or 30 good days. The last column raises the result to the power of twelve, for a year.

```python rodar
from math import comb


def passes(p, days=30, needed=27):
    total = 0
    for good in range(needed, days + 1):
        ways = comb(days, good)
        total += ways * p**good * (1 - p) ** (days - good)
    return total


print("good day  month passes   twelve months")
for p in (0.90, 0.95, 0.97, 0.98, 0.99):
    month = passes(p)
    print(f"{p:6.0%} {month:12.1%} {month**12:13.1%}")
```

Read the first row slowly. A service with 90% of good days **looks** made to measure for the 90% rule. It fails one month in every three. With 95%, it still gets through a whole year less than half the time. You need to come close to 98% of good days before a year with no breach is what you should expect.

::: teorema A target equal to the minimum fails often
Let $p$ be the chance that a day is good, with independent days, and $F(p)$ the chance of at least 27 good days in 30. Then $F$ grows with $p$, $F(0.90) < 0.65$, and $F(p) \ge 0.99$ requires $p \ge 0.9715$.
:::

::: demonstracao
For each day, draw a number between 0 and 1, and call the day good if the number is less than $p$. Raising $p$ without changing the draws can only turn bad days into good ones, never the other way round. So the number of good days does not fall, and neither does the chance of having at least 27. That proves that $F$ grows. The values come from the program's sum: $F(0.90) = 0.647$, and $F$ reaches 0.99 at $p = 0.9715$. Since $F$ grows, any smaller $p$ stays below 0.99.
:::

This is where the **reserve** comes from. It stops being the caution of the timid and becomes a number: for 99% confidence in a month, 97.2% of good days; for 95% confidence in a year, 97.8%.

The sum covers only the first condition. The second, the one about the worst day, is harsher: a single day above 1,800 ms fails the month, whatever the number of good days.

## Banco Cais's bad days have dates on them
Célia corrects the model at once. "My days are not a draw. The bad ones are the three at closing."

She is right, and the difference works in both directions. Suppose the three closing days are always bad, without going over 1,800 ms, and the other 27 are almost always good.

| Chance of each ordinary day being good | Chance that the month passes |
|---|---|
| 99% | 76% |
| 99.5% | 87% |
| 99.9% | 97% |

Closing spends the whole tolerance before the month begins. That leaves 27 days with no right to an error. Now look at the calendar. The manual says to round 90% of the days to the nearest whole number. That gives 25 in 28 days, 26 in 29, 27 in 30 and 28 in 31. **In any month, the rule tolerates three days.** A three-day closing fits exactly. A four-day one fails every month, for ever, however fast the rest may be.

```svg alt="Two 31-day calendars: with three slow closing days, the month passes; with four, it fails" legenda="Each square is a day. The tick is a good day, the dash is a day over the limit, and the X is the day that no longer fits."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Three days fit into any month</text><text x="14" y="52" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">closing of 3 days</text><rect x="18.0" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M224.39999999999998 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="251.79999999999998" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M257.79999999999995 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="285.2" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M291.2 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="318.59999999999997" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M324.59999999999997 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="352.0" y="62" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M358.0 74l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="18.0" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M224.39999999999998 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="251.79999999999998" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M257.79999999999995 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="285.2" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M291.2 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="318.59999999999997" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M324.59999999999997 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="352.0" y="92" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M358.0 104l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="18.0" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="122" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 134l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="122" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M224.39999999999998 134h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="251.79999999999998" y="122" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M257.79999999999995 134h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="285.2" y="122" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M291.2 134h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="386" y="52" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">28 good: passes</text><text x="14" y="190" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">closing of 4 days</text><rect x="18.0" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M224.39999999999998 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="251.79999999999998" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M257.79999999999995 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="285.2" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M291.2 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="318.59999999999997" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M324.59999999999997 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="352.0" y="200" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M358.0 212l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="18.0" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M191.0 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="218.39999999999998" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M224.39999999999998 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="251.79999999999998" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M257.79999999999995 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="285.2" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M291.2 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="318.59999999999997" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M324.59999999999997 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="352.0" y="230" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M358.0 242l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="18.0" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M24.0 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="51.4" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M57.4 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="84.8" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M90.8 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="118.19999999999999" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M124.19999999999999 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="151.6" y="260" width="24" height="24" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><path d="M157.6 272l4 5l8 -10" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round" /><rect x="185.0" y="260" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M191.0 272h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="218.39999999999998" y="260" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M224.39999999999998 272h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="251.79999999999998" y="260" width="24" height="24" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><path d="M257.79999999999995 272h12" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><rect x="285.2" y="260" width="24" height="24" rx="4" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><path d="M292.2 267l10 10M302.2 267l-10 10" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-linecap="round" /><text x="386" y="190" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">27 good: fails</text><text x="200" y="308" font-size="15" fill="#a9b7c6" text-anchor="middle">in 31 days, the rule asks for 28 good</text></svg>
```

That conclusion changes the conversation with accounting. The request stops being "be faster" and becomes "closing cannot grow into a fourth day, and in December it does". A translated requirement reaches the other department as a date, and not as a percentile.

## From the outer limit to the inner parts
The consumer measures up to 1,500 ms. The path has parts with different owners. A first budget for Banco Cais, with invented numbers:

| Stretch | Owner | Share of the time |
|---|---|---|
| Network between the two institutions | nobody in the house | 200 ms |
| Entry, certificate and authorisation | platform | 150 ms |
| Checking the consent | Open Finance | 100 ms |
| Reading the balance | balance system | 600 ms |
| Assembling and signing the answer | Open Finance | 150 ms |
| **Reserve** | architecture | 300 ms |

Three precautions keep the table from lying.

**Percentiles do not add up.** If each stretch meets its 95th percentile, the total may not. The proof is in [aula:metricapix]. The budget that works divides the risk as well: with five stretches, each answers for 1% of delays, and not for 5%. The full reasoning, with its proof, is in [aula:pixreal].

**The network has no owner, and has a share.** It goes into the consumer's time and does not appear on the house's dashboard. Measure the difference between the two numbers for a month and reserve by institution: the most distant one rules.

**The reserve needs a guardian.** If it belongs to nobody, the first team under pressure spends it. At Banco Cais it belongs to architecture, and anyone who wants a piece has to ask.

The internal goal of 1,200 ms, from the first pass, is the sum without the reserve: 200 plus 150, 100, 600 and 150. Now it has an explanation.

## The limits talk to one another, and the tightest one rules
The manual has two limits on volume. One counts calls **per minute and per institution**. The other counts calls **per month and per customer**. Read separately, they look independent. The program crosses the two, for an institution that fetches the balances of another's customers. The bands are the manual's [@in615, section 5.1.1].

```python rodar
def minimum_per_minute(consents):
    bands = [(1, 2500), (2, 5000), (3, 8000), (6, 10000)]
    millions = consents / 1_000_000
    for ceiling, tpm in bands:
        if millions <= ceiling:
            return tpm
    extra = -(-(millions - 6) // 2)
    return int(10000 + 2000 * extra)


minutes = 30 * 24 * 60
print("consents   per minute   per customer/month")
for millions in (0.2, 1, 3, 6, 8):
    n = int(millions * 1_000_000)
    tpm = minimum_per_minute(n)
    print(f"{millions:5} m {tpm:12} {tpm * minutes / n:14.0f}")
```

The last column is how many times, on average, each customer's balance can be queried in a month, if the provider applies the minimum per minute and the queries are spread evenly, day and night. The rule per customer guarantees at least 420. With a million customers, the limit per minute leaves 108. With eight million, 65, which is two queries a day.

```svg alt="Queries per customer per month allowed by the minimum per minute: 540 with 0.2 million customers, 108 with 1, 115 with 3, 72 with 6 and 65 with 8; the line marks 420" legenda="Each bar is a number of customers. To the right of the yellow line, the rule per customer governs; to the left, the limit per minute."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The limit per minute arrives first</text><text x="66" y="68" font-size="15" fill="#e6edf3" text-anchor="end">0.2 m</text><rect x="76" y="48" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="48" width="264" height="26" rx="4" fill="#34d399" /><text x="386" y="68" font-size="17" fill="#34d399" text-anchor="end" font-weight="700">540</text><text x="66" y="108" font-size="15" fill="#e6edf3" text-anchor="end">1 m</text><rect x="76" y="88" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="88" width="52.8" height="26" rx="4" fill="#fb8b8b" /><text x="386" y="108" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">108</text><text x="66" y="148" font-size="15" fill="#e6edf3" text-anchor="end">3 m</text><rect x="76" y="128" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="128" width="56.2222" height="26" rx="4" fill="#fb8b8b" /><text x="386" y="148" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">115</text><text x="66" y="188" font-size="15" fill="#e6edf3" text-anchor="end">6 m</text><rect x="76" y="168" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="168" width="35.2" height="26" rx="4" fill="#fb8b8b" /><text x="386" y="188" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">72</text><text x="66" y="228" font-size="15" fill="#e6edf3" text-anchor="end">8 m</text><rect x="76" y="208" width="264" height="26" rx="4" fill="#24303f" /><rect x="76" y="208" width="31.7778" height="26" rx="4" fill="#fb8b8b" /><text x="386" y="228" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">65</text><path d="M281.333 42V246" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" stroke-dasharray="7 5"/><text x="281.333" y="266" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">420, the rule per customer</text><text x="200" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">queries per customer in a month,</text><text x="200" y="306" font-size="15" fill="#a9b7c6" text-anchor="middle">if all are spread evenly</text></svg>
```

This is not a contradiction in the rule. Both are **minimums** that the bank has to accept, and it may offer more. It is a warning to those who consume: anyone who planned "balance refreshed every two hours" for a million customers, counting on 420 calls a month, will run into the other wall. They have to choose **whom** to refresh more often.

For the provider, the surprise is in the total limit. Ten thousand a minute is 167 a second, coming from one institution, at one endpoint. Two institutions of that size, at two endpoints each, go past 600. The minimum capacity required is 300 a second, adding everything together [@in615, section 5.1.2]. A large bank reaches the next step through its neighbours' arithmetic, and the rule says to expand by 150 at a time, every time the limit is reached.

The regulator knows about this tension. The note that justified version 7.0, in 2025, says that the number of consents had tripled since the previous review of the limits, in mid-2022, and that there was pent-up demand and decisions being taken on out-of-date data [@in615, note 281/2025, para. 4]. The limits were adjusted because of that. **A number in a rule is a decision with a date**, and the next version already has a reason to exist.

# linhas
## Line by line, now in the clauses the dashboard does not show
The previous section dealt with speed and volume, which fit on a chart. This one reads the clauses that tend to be discovered by letter: the age of the data, the clocks of the authorisation, the version, the reporting and what happens after a failure.

## The age of the data: showing the time is one duty, and the limit is another
Article 6-A has two parts, and the Banco Cais team knew only the first. The bank has to state the date and time of the last update and those of the sharing. **And** the shared data may be, at most, five minutes behind what the bank shows in its own channels, for account balances and transactions, and one hour in other cases [@res32, art. 6-A].

Look at the yardstick. It is not five minutes in relation to the truth. It is five minutes in relation to **the bank's own app**. It is a rule about equality disguised as a rule about time. If the app shows yesterday's balance, the API may show yesterday's balance. If the app shows the current one, the API may not show the one from twenty minutes ago.

This transforms the decision of day 27. The read copy is only of use if three things exist.

1. **A measure of the lag, in production.** Not the average lag. The day's worst, with its time.
2. **A behaviour for when it goes over the limit.** There are two choices, and both hurt. Going back to the old system brings the slowness back at the worst moment. Answering with an error respects freshness and spends availability.
3. **The same yardstick in the app.** If the app becomes faster tomorrow, the API stops complying without anyone having touched it.

```svg alt="Scale of the copy's lag in minutes: up to 3, the copy answers; from 3 to 5, it answers and warns; above 5, back to the source" legenda="The dashed line is the limit in the rule. The number 3 is Banco Cais's choice."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">What to do with the age of the balance</text><rect x="20" y="70" width="135" height="44" rx="4" fill="#10352a" stroke="#34d399" stroke-width="2"/><rect x="155" y="70" width="90" height="44" rx="4" fill="#3f3310" stroke="#facc15" stroke-width="2"/><rect x="245" y="70" width="135" height="44" rx="4" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2"/><text x="87.5" y="97" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">answers</text><text x="200" y="97" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">warns</text><text x="312.5" y="97" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">back to source</text><path d="M20 128H380" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><path d="M20 122V134" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><text x="20" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M155 122V134" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><text x="155" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><path d="M245 122V134" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><text x="245" y="152" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M380 122V134" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" /><text x="380" y="152" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><text x="200" y="174" font-size="15" fill="#a9b7c6" text-anchor="middle">lag of the copy, in minutes</text><path d="M245 52V134" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 4"/><text x="245" y="48" font-size="15" fill="#fb8b8b" text-anchor="middle">limit in the rule</text><text x="14" y="206" font-size="15" fill="#34d399" text-anchor="start">green: the copy answers</text><text x="14" y="230" font-size="15" fill="#facc15" text-anchor="start">yellow: it answers, and on-call knows</text><text x="14" y="254" font-size="15" fill="#fb8b8b" text-anchor="start">red: source, with a cap; the rest, error</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M20 128H380"/></circle></svg>
```

One defensible choice for Banco Cais: with up to three minutes of lag, the copy answers. Between three and five, it answers and warns the on-call team. Above five, the query goes back to the source, with a maximum number per second, and whatever exceeds it receives an error. The number three belongs to the house. It is this family's reserve, as the 300 ms were for speed. What happens with a lagging replica in general is in [aula:replica].

## The authorisation has different clocks, and the screen does not warn you
The time limits below are not in the API Manual. They are in the technical contract, published by the Open Finance governance body.

| What the person authorises | To confirm at their own bank | Once confirmed |
|---|---|---|
| Sharing data | 60 minutes, or the request is rejected | valid for the period agreed, and can be renewed |
| A payment | **5 minutes**, or the request is rejected | 60 minutes to be used, or it lapses |

The sources are [@consentimentos; @pagamentos], in versions 3.3.1 and 4.0.0. The period for sharing data was once limited to twelve months. Since October 2023, it has to be compatible with the purpose, with no numerical ceiling [@rc1, art. 10, § 1, III].

Five minutes sound like plenty until you add up real life: the person receives the screen, opens the bank's app, waits for the update, mistypes the password, looks for their glasses. Each screen the bank puts in that path spends time that has an owner and an end. A translated requirement here would be: "from redirection to the confirmation screen, up to 8 seconds in 95% of cases, measured on the device". Nobody wrote that number in the rule. It is what the five minutes ask of those who know their own customers.

**And on the way out?** People can withdraw whenever they like. For data, withdrawal has to be immediate. For payment initiation, within a day. In both cases, the other side has to be told immediately [@rc1, art. 15, §§ 3 and 4].

A classic defect lives here. To save time, the team stores the answer "this consent is valid" for ten minutes. Speed improves, and for ten minutes the bank hands over the data of someone who has already said no. "Immediate" and "store for ten minutes" do not go together. The way out is for the withdrawal to **knock down** the stored answer, instead of waiting for it to expire.

## Repeating the order must not pay twice
The initiator sends the order and receives no answer. Did the line drop before or after the bank processed it? It does not know. It will try again, and rightly so.

The contract solves this with a key: every order carries a mandatory identifier, and the bank promises that the same key will not create two payments. If the key comes back with different content, the answer is a specific error [@pagamentos]. The mechanism is the one in [aula:idem]. What changes here is that the promise crosses two companies, and so it has to survive a change of version, a disaster recovery and a new team.

Three questions for the design. For how long is the key remembered? What is the answer to a repetition that arrives **while** the first is still being processed? And, if the bank has restored yesterday's backup, where are today's keys?

## Two versions on air are two services in the measurement
An API gains a new version that does not talk to the previous one. For a time, the two live together. The manual says to measure speed and availability **separately** for each major version [@in615, sections 5.3.2 and 5.4.2].

The consequence shows up in cost spreadsheets. While both are live, the bank has two targets, two alerts and two chances to fail. The old version receives fewer and fewer calls, and its percentile comes to depend on a handful. With twenty requests in a day, the 95th percentile is the nineteenth answer in ascending order: **two** slow answers fail the day. And that is the version nobody looks after any more.

So the end needs a date and an owner, as the beginning did. The governance body checks whether old versions are still on air after the deadline and requires them to be taken down [@in706, section 2.2].

## Complying and not being able to prove it
The speed that counts is the one reported by the consumer. The bank reports its own as well. A central platform matches the two records of the same call. The reporting targets are: 95% of records by 8 am the next day and 99% within seven days. Unmatched records cannot exceed 5% by the first deadline; by the second, unmatched or inconsistent ones cannot exceed 1% [@in706, section 2.4].

Think about what that creates. A bank with an excellent API and a nightly reporting process that fails on Tuesdays is non-compliant. And an unmatched record may be the other side's fault. **The requirement includes the evidence**, and the evidence is a system, with its own availability, on-call rota and owner. It is rarely drawn in the design.

## On the other side of the counter: Banco Cais consumes too
Almost every large participant plays both parts. In the morning, it provides data. In the afternoon, it fetches other banks' data, to show customers all their accounts in one place. The consuming team has requirements of its own, and they are rarely written down.

**How long to wait.** The contract gives up at fifteen seconds [@in615, section 5.5]. A screen with five banks cannot wait fifteen seconds for one. Show the four that arrived, say which is missing and bring in the fifth afterwards. The screen's maximum time is a product decision, with the limit in the rule as its ceiling.

**Whom to ask about more often.** With the limit per minute from the previous section, refreshing everyone equally is a waste. Someone who opened the app today matters more than someone who has not been in for three months. And a person who has not opened it for three months raises another question: does the purpose of that consent still exist? The rule asks for data that is relevant to the agreed purpose [@rc1, art. 12].

**What to do with "I do not know".** An account that did not answer does not have a zero balance. It seems plain when written like this, and the error is common: the total on the screen comes out lower, without warning, and the person decides on the strength of it. Show the age of each number. The field exists, because the provider is obliged to send it.

**Reporting as well.** The number that judges the other bank is yours. If your reporting fails, you damage a competitor's measurement, and they yours.

Those who play both parts have a rare advantage in negotiation: they can treat others as they would like to be treated and measure whether they are. A monthly page with the two columns, how we provide and how we receive, convinces a board faster than an article in a rule.

## The ladder after a failure
What happens when the month closes outside the rule? The word "fine" turns up early in meetings. The monitoring manual describes something else, a ladder of explanations [@in706, sections 3.2 to 3.4].

| Step | When | What is handed over | Who is exposed |
|---|---|---|---|
| 1 | first failure | report on what happened, within 5 working days | the head of Open Finance takes note |
| 2 | another failure in the same item, within three periods | plan with dates, within 10 working days | the same person signs |
| 3 | another failure after the plan | the case goes to the Central Bank, with its history | the institution |

Two details change the sums for whoever decides. Repetition counts **even if the failure is in another API** under the same item. And each institution's performance is published, by name, on a dashboard open to the public [@in706, sections 3.3 and 4.1].

Since October 2026, the word "performance" has also been in the article that lists each participant's responsibilities, next to security and confidentiality [@rc1, art. 31]. And a new article changes who needs to know: the board of directors has to take note of the report, see that failures are corrected in time and **provide the means** for the work to be done [@rc1, art. 48-A]. A budget request that quotes that article starts from a different place. It stops being "technology wants this" and becomes "the board answers for this".

What each step means in terms of punishment is a question for the legal team. For the design, the reading is direct: the ladder measures **memory**. One failure may be bad luck. Three, in the same item, become a history.

## When the data travels on with a partner
Banco Cais fetches its customers' data from other banks and wants to pass it to a financial planning company, which is not authorised by the Central Bank. How far does the requirement reach?

The change of October 2026 answered with a role and a name. Whoever received the data through Open Finance and passes it on is the **integrating institution**. Whoever receives it is the **partner entity**. The customer has to give express consent **for each partner**, in the integrator's environment, with the partner clearly identified [@rc1, arts. 2, 36 and 38-A]. This also covers what was worked out from the data, such as a credit score, if the person can still be identified. And it applies between companies in the same group.

Translated into the design: responsibility for availability, integrity, security and performance stays with the integrator [@rc1, art. 39]. So it needs a named door for each partner, a record of what went out through it and a way of closing it when the person says no. A weekly export by file, which looked practical, has no idea what to do with a withdrawal on a Tuesday.

The end is written down too: once the purpose is over, the data has to be erased [@rc1, art. 36, § 7]. The path to that, with the order of the copies, is in [aula:titular]. Contracts that already existed go into a schedule of adjustment set by the Central Bank [@rc1, art. 52-A]. Check where it stands before you design.

## From the sentence in the rule to the test that runs every night
A record describes. A test checks. Three of the six families translate well into a program: speed, availability and quantity have a written formula, window and rounding. The program that judges the month can be the same one that judges yesterday, with the text of the rule and its version next to the code.

Others do not let themselves be translated whole. "Do not create obstacles" depends on comparing two journeys. You can measure the number of screens and the time each one takes, in the app and in the Open Finance journey, and raise a hand when the difference grows. The judgement stays with people. Where to draw that line is the subject of [aula:normacodigo].

And what about asking a language model to read the manual and write the tests? Anmol Singhal and Travis Breaux tried something similar with 13 state laws in the United States on data breaches. The representations generated, in code, passed about 89% of the tests [@singhal2025, p. 1]. That is a good result for a draft. For a rule with a ladder of measures, one error in every nine items is a lot. The reasonable use is as one more reader: ask for the translation, compare it with your own and investigate the differences. What cannot happen is that nobody has read the text.

There is a test no model can do for you. Change the version of the manual at the top of the record and ask **which programs have to change**. If nobody can answer within a day, the rule is scattered, and the next version will find you that way.

## The requirement record, filled in
The model fits on one page and sits next to the dashboard.

::: exemplo Record OF-07, speed of the balance
**Text and version.** API Manual 7.0 (IN BCB 615), sections 5.3.2 and 5.3.3, read on 30 December 2026.

**Complete measure.** The day's 95th percentile, per major version, up to 1,500 ms. The month complies with 90% of days good, rounded, and no day above 1,800 ms. Outside the count: answers about traffic or quantity limits.

**Who measures.** The consumer. Our number counts only when theirs is missing.

**If it fails.** Report within 5 working days; a plan if it repeats.

**House target.** 1,200 ms at our exit, on 98% of days. *Reason:* 97.8% gives a 95% chance of a clean year; the 300 ms cover the network and surprises.

**Part of the design.** Read copy of the balance, with a lag of up to 3 minutes. Above 5, back to the source with a cap.

**Owner.** Nanda answers for the record. Célia, for the balance. Igor, for the entry.

**Signal.** Second bad day in the month, or any day above 1,650 ms. Who receives it: the on-call team and Nanda.

**What we do not know.** The difference between our time and the consumer's at two institutions that do not report every day.

**Review.** When a new version of the manual comes out, or in June.
:::

Compare it with the sentence it replaces: "the balance API must answer in 1.5 seconds". The sentence fits on a slide. The record fits into an argument at nine o'clock at night.

# quebre
## "We are within the manual": the competitor in the queue at the back
The story is invented, with invented numbers. The people are those of Banco Cais, and there is a new one: Tânia, whose job is to keep customers.

Thursday, planning meeting. The balance system can handle 900 queries a second. The bank's app uses 500. Open Finance used 150 in January and uses 340 now. At the next closing, the total will go beyond what exists.

Igor brings the proposal ready made, and it is good engineering. Two queues. When things get tight, the app's goes ahead. Open Finance's waits.

"Waits how long?", asks Paulo.

"Up to 1,450. The manual allows 1,500. **We are within the manual**."

Tânia likes it. Last quarter, 11 thousand customers took their credit to another bank, and almost all of them had shared their data a few weeks before. She has a list of who is likely to be next, made by a model. She wants to use the new version of the app to send a message: "Review who you are sharing your data with".

Paulo looks at the principal architect, Ruth, who until then had only been taking notes. "Any problem?"

### What each person is protecting
**Igor** protects whoever is in the app at six in the evening, at the supermarket till. If the balance does not open, the person hands back the rice. He has been on call on a night like that and does not want another.

**Tânia** answers for a retention target that has fallen by four points. Her model is not a whim. João Gonçalves de Brito and colleagues trained models with data on about 3.2 million customers of a large Brazilian institution. They report 91.5% accuracy in predicting data leaving, and write that retaining those likely to share with competitors is crucial to avoid losing market share [@brito2025, p. 1-2]. Predicting departure is current practice. What is done with the prediction is the question.

**Paulo** has to approve 2.4 million to expand the balance system, or not have to. Igor's proposal puts the purchase off until next year.

**Nanda**, from Open Finance, is on holiday. The agenda did not say the subject was hers.

**Ruth** designed the bank's queueing system, three years ago. Igor's idea uses her work, the way she taught it.

### The two sentences that do not fit
Ruth asks for ten minutes and puts the resolution up on the screen.

Tânia's message falls first. The institution that transmits the data is forbidden to **propose to the customer that they withdraw** their consent. Until October there was an exception, for justified suspicion of fraud. The new wording removed it, and fraud was given a path of its own [@rc1, art. 15, §§ 2 and 5]. "Review who you are sharing with", sent to a list of those likely to leave, is a proposal to withdraw with good manners. The management screen, where people see and end whatever they like, is mandatory and is still there. The difference is who starts the conversation, and with what list in hand.

The queue is harder. The manual says 1,500, and 1,450 is less. Ruth reads out another article: non-discriminatory access, with up-to-date data, with no windows and "without priority among participants". "That forbids preferring one bank to another", says Igor. "I treat all the other banks alike. **All** of them wait."

It is a good argument, and Ruth takes it seriously. The text speaks of participants, and the bank's own app is not an outside participant. For payments, the rule is explicit: there can be no discrimination in relation to the bank's own channels [@rc1, art. 29]. For data, the comparison with the house appears under freshness, and not in the queue. There are two possible readings, and neither is hers to choose. She says so out loud: "I do not know whether it is forbidden. I know it is the kind of thing we will have to explain in writing, and I want to know the sentence".

Silence. Ruth tries: "'At peak times, we gave preference to our customers and made the customers who were comparing us wait'. Would anyone sign that?"

### What economics already knew
Banco Cais's situation has had a name for decades. A company controls a part that its rivals need and also competes for their customers. Nicholas Economides showed, in a model from 1998, that it always has an interest in worsening the quality of what it delivers to rivals, and not in worsening it for everyone, itself included [@economides1998].

Randolph Beard, David Kaserman and John Mayo added, in 2001, the point that fits Open Finance. In their model, the incentive for this sabotage appears **when the price of the part is regulated** [@beard2001]. It makes sense. Someone who cannot charge more for access can still deliver it worse. In payment initiation, reimbursement between institutions is forbidden for any call. For transaction data, up to 120 calls a month per customer cannot be charged for [@rc1, art. 43].

We read both abstracts. They are mathematical models of telecommunications and of inputs, and the step to banking is this lesson's. They do not say that Igor is ill-intentioned. They say something more useful: **with these rules, degradation will look like a good idea to honest people**, several times a year, with a technical justification. That is why the answer cannot depend on the character of whoever is in the room.

There is a Brazilian sign pointing the same way. Eduardo Melo interviewed employees of a large bank, in 2022. Some reported signs that certain institutions were not trying hard enough to make the system work, against the spirit of fair play [@melo2023, p. 86]. These are accounts from a single bank, early in the roll-out, about third parties. They serve to show that the suspicion exists, and that it will be directed at Banco Cais too.

### Four ways out, and none of them free
| Way out | Gains | Pays |
|---|---|---|
| Queue by origin, as Igor proposed | puts off 2.4 million; the app does not suffer | a sentence nobody wants to sign; no reserve in the 1,500 |
| All alike, in a single queue | the sentence is painless to write | at the peak, both sides suffer, including the supermarket till |
| Queue by **type of request**, for any origin | protects what is urgent, inside and outside | requires classifying requests and resisting exceptions |
| Buy capacity now | solves the next year | 2.4 million, and four months the bank does not have |

The third way out changes the question. Instead of "whose request is it?", it asks "what happens if this request waits?". Someone looking at their balance now, in any app, goes ahead. A background refresh, overnight or routine, waits, whether it is Banco Cais's or somebody else's. Hao Xu and Juan Colmenares describe a mechanism of this family: the system accepts or refuses each request according to the predicted time and the objective of its class, with protection so that no class goes unserved [@xu2023, p. 1]. The authors worked at the company that uses the system.

The protection is the part Ruth underlines. Without it, the "background" class becomes the new name of the queue at the back. If nine out of ten requests from other banks fall into that class, and one in ten of ours, the rule is equal on paper and unequal in effect. It is measured every month: **the wait of each origin, side by side, within the same class**. And the bank asks the other institutions which calls have a person waiting, because it cannot know that on its own.

```svg alt="Above, the queue by origin: the bank's customers go through and other banks' wait. Below, the queue by type: requests with a person waiting go through, from any origin, and the rest come next" legenda="The colours are the origin of the request. The figures are people waiting, and the squares are background refreshes."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">The same scarcity, two questions</text><text x="14" y="56" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">whose request is it?</text><circle cx="40" cy="74" r="6" fill="#6aaeff"/><path d="M31 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="70" cy="74" r="6" fill="#6aaeff"/><path d="M61 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="100" cy="74" r="6" fill="#6aaeff"/><path d="M91 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="130" cy="74" r="6" fill="#6aaeff"/><path d="M121 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="160" cy="74" r="6" fill="#6aaeff"/><path d="M151 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="190" cy="74" r="6" fill="#6aaeff"/><path d="M181 94q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="40" cy="114" r="6" fill="#f472b6"/><path d="M31 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="70" cy="114" r="6" fill="#f472b6"/><path d="M61 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="100" cy="114" r="6" fill="#f472b6"/><path d="M91 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="130" cy="114" r="6" fill="#f472b6"/><path d="M121 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="160" cy="114" r="6" fill="#f472b6"/><path d="M151 134q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="190" cy="114" r="6" fill="#f472b6"/><path d="M181 134q0 -12 9 -12t9 12z" fill="#f472b6"/><path d="M214 84H290" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M214 124H290" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round" stroke-dasharray="6 5"/><text x="300" y="89" font-size="15" fill="#34d399" text-anchor="start">goes through</text><text x="300" y="129" font-size="15" fill="#fb8b8b" text-anchor="start">waits</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M214 84H290"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4.5s" repeatCount="indefinite" path="M214 124H290"/></circle><path d="M14 150H386" fill="none" stroke="#334155" stroke-width="2" stroke-linecap="round" /><text x="14" y="178" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">who is waiting?</text><circle cx="40" cy="196" r="6" fill="#6aaeff"/><path d="M31 216q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="70" cy="196" r="6" fill="#f472b6"/><path d="M61 216q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="100" cy="196" r="6" fill="#6aaeff"/><path d="M91 216q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="130" cy="196" r="6" fill="#f472b6"/><path d="M121 216q0 -12 9 -12t9 12z" fill="#f472b6"/><circle cx="160" cy="196" r="6" fill="#6aaeff"/><path d="M151 216q0 -12 9 -12t9 12z" fill="#6aaeff"/><circle cx="190" cy="196" r="6" fill="#f472b6"/><path d="M181 216q0 -12 9 -12t9 12z" fill="#f472b6"/><rect x="31" y="236" width="18" height="18" rx="4" fill="#6aaeff"/><rect x="61" y="236" width="18" height="18" rx="4" fill="#f472b6"/><rect x="91" y="236" width="18" height="18" rx="4" fill="#6aaeff"/><rect x="121" y="236" width="18" height="18" rx="4" fill="#f472b6"/><rect x="151" y="236" width="18" height="18" rx="4" fill="#6aaeff"/><rect x="181" y="236" width="18" height="18" rx="4" fill="#f472b6"/><path d="M214 206H290" fill="none" stroke="#34d399" stroke-width="3" stroke-linecap="round" /><path d="M214 246H290" fill="none" stroke="#facc15" stroke-width="3" stroke-linecap="round" /><text x="300" y="211" font-size="15" fill="#34d399" text-anchor="start">goes through</text><text x="300" y="251" font-size="15" fill="#facc15" text-anchor="start">next</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.2s" repeatCount="indefinite" path="M214 206H290"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M214 246H290"/></circle><circle cx="24" cy="284" r="6" fill="#6aaeff"/><text x="36" y="289" font-size="15" fill="#e6edf3" text-anchor="start">our app</text><circle cx="214" cy="284" r="6" fill="#f472b6"/><text x="226" y="289" font-size="15" fill="#e6edf3" text-anchor="start">another bank</text><text x="200" y="314" font-size="15" fill="#a9b7c6" text-anchor="middle">square: background refresh</text></svg>
```

### What they did, and what each person paid
Paulo chose the third way out, with half the purchase brought forward: 1.2 million. The next closing had two bad days instead of four. Igor redid three weeks of work. He was right about the supermarket, and the record says so, with his name.

Tânia lost the message and did not like it. She gained something else: the list started to trigger an **offer**, in the usual channel, outside any Open Finance journey, at the rate the customer would find on the other side. Matching a competitor's proposal is competition. Frightening the customer into closing the door is not. The cost came out of her margin, and the retention target recovered one of its four points.

Ruth paid with time and with a little friendship. And she had to acknowledge a failing of her own: the queueing system she had designed accepted "origin" as a criterion, without asking anything of whoever used it. Today it asks for a reason and an end date.

There was another decision that could be defended: Igor's way out, for two months, **declared** to the Open Finance governance body, with the purchase plan. It protects the supermarket and admits the inequality in public. Whoever chooses it needs the legal team's reading first, and has to be able to stand the answer.

::: exercicio Write the minutes in six lines
You are Ruth. Write the record of the decision about the queues. It will be read by Nanda, when she comes back from holiday, and perhaps by the supervisor, in a year's time.
:::
::: solucao
One version: "We decided to order balance queries by type of request, and not by who is asking. We rejected preference for our own app: the reading of article 42 on that point is with the legal team, until the 20th, and we do not want to depend on it. Queries with a person waiting go ahead, from any origin. Background ones are guaranteed at least 20% of capacity. Every month we publish, within the bank, the wait of each origin by class; a difference above 10% comes back to this table. We are buying 1.2 million of capacity, for June. Nanda takes over the rule on Monday and may reopen it."

**Marking, from 0 to 5.** States the criterion and what was rejected (1). Records the doubt about the reading with an owner and a date, claiming neither prohibition nor permission (1). Brings a measure that would show inequality, with a limit (2). Returns the decision to the person who owns the subject and was not in the room (1). Two points are lost for writing "we are compliant" without saying who read the rule. One is lost for telling the story of Tânia's message as an accusation.
:::

The limit: if, knowing of the prohibition, someone sent the message about withdrawal, or asked for the doubt about article 42 to be taken out of the minutes, the conversation would no longer be one between departments. The route would be compliance, or the whistleblowing channel.

**One step up.** A principal does not win this argument with the article in hand. They win it because they brought a way out that protects the supermarket, and because they said "I do not know" about the part they did not know. The neutrality of the post lies there: at the same table, Ruth defended Igor's customer and the customer who was leaving. Someone who runs the organisation reads deeper. Paulo gave Tânia a retention target and Igor a stability target, and gave nobody the target of treating the competitor well. The proposal that arrived was the exact sum of his targets. A director who did not like the idea should begin by rereading what they asked for. And the board, which since October has answered for providing the means, can ask the question nobody asked on Thursday: who, in this house, gains anything when the other bank's customer is well served?

## Europe has already punished one screen too many
Banco Cais's debate took place for real somewhere else, with another kind of obstacle. In Europe, the 2019 rule also forbids a bank's interface to create obstacles. What would an obstacle be? In 2020, the European banking authority answered with examples. Redirecting customers to their own bank is not, in itself, a problem. It becomes one when it creates unnecessary friction, or when authenticating that way is more work than going straight into the bank's app [@eba2020, para. 6].

In February 2022, the Czech central bank fined an institution. Its interface required two full authentications and asked people to type in the account number by hand. The decision rested on the European interpretation of 2020 [@schweigl2026, p. 139]. The source is an article by someone who heads the legal department of a company in the sector, and he says so.

Notice what was punished. No percentile. Two screens. A speed dashboard would have shown nothing, and might have shown excellent times, because those who give up halfway do not wait for the answer. **The most expensive requirement in that case had no number**, and so it is likely that nobody saw it as a requirement. The team that built it probably called it security.

In Brazil, the customer experience manual is direct: do not create mechanisms that lead the customer to give up, voluntarily or involuntarily. It gives as examples redundant screens and information, offers in the middle of the journey and language that creates uncertainty [@in760, section 2]. "Involuntarily" is the hard part. It removes the need to prove intent.

## The target that teaches people to aim badly
A team receives the order "P95 below 1,500". Within three months, it gets 1,490 every day. The distribution has changed shape: half the answers, which used to take 300 ms, now take 900. Nobody made anything worse on purpose. The team removed a copy that helped the fast cases, because it cost money and did not move the indicator.

The manual gives a clue against this: it asks for indicators without a target to be followed as well, such as the average time up to the 95th percentile [@in615, section 5.3.2]. A number without a target is the best place to see what the target is causing. At Banco Cais, the record gained a line: "if the median rises by 30% without the percentile changing, someone explains". What targets do to people is studied in [aula:metricapix].

## The requirement that aged on the wall
In July 2025, an instruction replaced version 6.0 of the manual with 7.0 and changed the traffic limits. In January 2026, the monitoring manual moved to version 3.0. In April, the security one reached 5.0. In July, the scope one went to 8.0 and the customer experience one to 9.0. In October, the main resolution itself changed [@in615; @in706; @in720; @in759; @in760; @rc1].

That is at least six changes in sixteen months, in different documents. A poster with "the Open Finance numbers" ages before it fades. The most treacherous case is the one about withdrawal: the old text allowed a bank to propose ending the consent on justified suspicion of fraud, and the new one does not. A screen built according to the rule in September breaches the rule in November, without a single line of code having changed.

The defence fits into a monthly half-hour task: open the page of each rule in the record, check the version and note the date. When it changes, the question is "which records quote this article?". Comparing two wordings, sentence by sentence, is in [aula:norma].

## When to do less
A small institution, taking part by choice, with forty calls a day, does not need queues by class or a reserve worked out with a binomial. With so few calls, the percentile is close to chance. It needs the records for speed, freshness and withdrawal, a supplier that hands over the numbers and someone who reads the rules every month.

Nor does it make sense to translate everything to the same depth. Three questions put the work in order: does the failure reach a person who is waiting? Does it repeat itself every month? Does someone outside notice before we do? Two "yes" answers call for a full record. For the rest, one line with the article and the owner will serve until the next review.

# agora
## Exercises, from the minute to the month
The challenge in the first pass turned percentages into minutes. These travel the other way: from the minute to the decision.

::: exercicio A 31-day month, read twice
In a 31-day month, a high-frequency API had 28 good days, two days at 1,620 ms and one at 1,810 ms. (a) Does the month comply? (b) A colleague proposes leaving out the 1,810 day, "because it was the network's fault". What do you check? (c) What would the result have been with 1,790?
:::
::: solucao
(a) No. Ninety per cent of 31 is 27.9, which rounds to 28. The first condition was met. The second was not: the ceiling for the other days is 1,800.

(b) The time considered is the one the consumer reports, and it includes the network. The manual does not list the network among the exclusions. Only answers linked to traffic and quantity limits stay out. It is worth checking whether there were unmatched or inconsistent records that day, because that is discussed with the metrics platform, and not with the arithmetic.

(c) Compliant, by 10 ms. And with the whole tolerance spent: 31 minus 28 is three days, and all three were used.
:::

::: exercicio The fastest copy in the world
The copy of the balance answers in 90 ms. Its lag behind the main system was, over the week: 40 seconds on six days, and 11 minutes on Saturday, from 2 am to 5 am. The bank's app reads from the main system. (a) What is outside the rule? (b) Which dashboard would show it, and which does not? (c) The team suggests that the app should read from the copy too. What changes in terms of the rule, and what changes for people?
:::
::: solucao
(a) Freshness, in the small hours of Saturday. The limit is five minutes in relation to the bank's own channels.

(b) The speed one looks perfect. So does the availability one. Only a lag dashboard, with the worst value of the period, shows the 11 minutes. The week's average would be little over a minute and would hide the case.

(c) The comparison is now with an app that is also behind, and the API is within the rule again. For people, it got worse: now **everyone** sees an old balance on Saturday, including whoever is at the chemist's. It is a good example of meeting the rule while making the service worse. Whoever proposes it has to say out loud what they are trading.
:::

::: exercicio How many times a day?
An institution has 2 million customers with a consent at another bank. It wants to refresh each one's balance 4 times a day. The other bank applies the manual's minimums. (a) How many calls a minute is that, spread evenly over a 30-day month? (b) Does it fit? (c) Propose a policy that fits and say who is worse off.
:::
::: solucao
(a) $2{,}000{,}000 \times 4 \times 30 = 240$ million a month. The month has 43,200 minutes. That is about 5,556 a minute.

(b) No. With up to 2 million consents, the minimum is 5,000 a minute. And "evenly" is optimistic: demand rises during the day. The limit per customer is not in the way, because 120 a month is well below 420.

(c) Example: refresh when the person opens the screen, plus once a day for those who opened it in the last week, and once a week for the rest. Those who rarely come in, and receive an alert based on an old balance, are worse off. The screen should state the date. Accept other policies that show the sum and name who loses.
:::

::: exercicio The reserve has a price
Nanda showed that 97.2% of good days gives a 99% chance of a compliant month. Today the service has 96%, which gives 96.9%. Going up to 97.2% costs 600 thousand. (a) How many months outside the rule should be expected per year today, and afterwards? (b) What does this sum leave out? (c) Paulo says: "one report a year is cheap, do not spend it". Answer him.
:::
::: solucao
(a) Today, $12 \times 3.1\% = 0.37$ months a year, or one every three years or so. Afterwards, $12 \times 1\% = 0.12$, one every eight years.

(b) The independence between days, which Célia has already refuted. The second condition, about the worst day. Repetition in the same item, which leads to the next step. The people who waited. And the public dashboard with the bank's name on it.

(c) He may be right, and the sum supports him more than it seems. A good answer does not contradict him on principle. It says: "agreed, as long as closing does not grow into a fourth day. If it does, it stops being one report a year and becomes every month, and the third time it is the board that signs the plan. I propose spending 80 thousand on closing, and not 600 on the rest". Moving the target of the spending is worth more than defending the reserve.
:::

::: exercicio Is it an obstacle?
For each case, say whether there are signs of an obstacle, and what you would measure. (a) In the Open Finance journey, the bank asks for the password and the fingerprint; in the app, only the fingerprint. (b) Before confirming, a notice appears: "Warning: you are sending your data outside the bank's secure environment". (c) The bank shows the exact list of data and the period, on one extra screen, because tests showed that people did not know what they were authorising. (d) The confirmation screen takes 9 seconds to open.
:::
::: solucao
(a) Strong sign. Authentication has to be compatible with that of the bank's own channels, including factors, steps and duration [@rc1, art. 17, § 1]. Measure both journeys on the same device.

(b) Strong sign. Language that affects the perception of security is among the examples in the customer experience manual. It is also false: the environment on the other side is regulated.

(c) The difficult case. Informing clearly is a duty, and an unnecessary step is forbidden. The answer depends on whether the same information fits on the screen that already exists. Take the test results to the governance body instead of deciding alone.

(d) It is not an extra screen, and it has the same effect. Compare it with the time of the equivalent screen in the app and with the five minutes of a payment. If only this journey is slow, the question "why?" needs a written answer.
:::

::: exercicio Prove what the rounding guarantees
The manual requires 90% of the days in the month, rounded to the nearest whole number. Prove that, in any month from 28 to 31 days, the number of bad days tolerated is the same. Then say what would happen in an imaginary month of 36 days.
:::
::: solucao
The days required are the whole number nearest to $0.9n$. The days tolerated are $n$ minus that, that is, the whole number nearest to $0.1n$, when there is no tie. For $n$ between 28 and 31, $0.1n$ goes from 2.8 to 3.1, and the nearest whole number is 3 in every case.

With 36 days, $0.1n = 3.6$ and the tolerance would be 4. The rule changes step at 35, when $0.1n = 3.5$ and the text of the manual does not say which way to round. No month gets there. Anyone who reuses the formula for a quarter, though, will come across such cases.
:::

## Qualifying case: the week before Christmas
::: exercicio What do you recommend on Monday, 14 December?
Banco Serra do Mar, which is fictional, has 6 million customers and plays both parts in Open Finance. You are the principal architect. Invented numbers.

1. The balance has already had two days above 1,500 ms in December, with a peak of 1,690. The year-end closing is on the 29th, 30th and 31st, and is usually the worst.
2. The same API failed the month in October. The report was handed in.
3. A read copy is ready. Its lag is 50 seconds, with one episode of 7 minutes last week.
4. Retail expects, between the 18th and the 24th, three times the normal volume of Pix, including payments initiated in shops.
5. A new version of the payments API has to go into production by 15 January. The team is the same as the copy's.
6. The commercial director wants to reduce "temporarily" the traffic of the two institutions that query the most. They account for 55% of the calls.
7. The process that sends records to the metrics platform has failed on three nights this month.
8. A colleague on call says she is at her limit: it has been four nights in ten days.

Write the recommendation on one page: what to do by the 18th, by the 28th and in January; what to refuse; who has to decide; and what to tell the board about December's risk.
:::
::: solucao With comments, and more than one defensible answer
**The sum that puts everything in order.** December has 31 days, and the tolerance is three. Two have gone. With three bad closing days, there would be five. The month fails, unless two of the three are good. And October has already failed: it would be the second failure in the same item within three periods, which leads to the signed plan.

**The copy.** There are two good answers. The first switches the copy on on the 26th, for closing only, going back to the source above five minutes of lag, after explaining last week's 7 minutes. The second accepts December's breach, writes the plan before being asked and switches the copy on in January. The weak answer switches the copy on today, in the busiest week, with an unexplained episode.

**The commercial director's request.** Refuse it, with the alternative ready. Whoever applies a limit has to respect the minimum per institution, according to its consents. Choosing two by name is treating them differently. If total capacity runs out, there is a path laid down, with expansion. What is acceptable: separating queries with someone waiting from background ones, for **all** origins.

**The shops' Pix.** This is the week in which a failure hurts the most people. Nothing changes in payments between the 17th and the 26th. January's version is prepared in a test environment.

**The reporting.** Three failed nights can fail a good month. It is cheap to repair, and hardly anyone will mention it at the meeting. A good answer puts it on the list for the 18th.

**The colleague.** Fact 8 is not a human detail at the end of the list. It is a risk to the plan: the tired person is the one who will switch on the copy at two in the morning. The rota changes before the dates, and the first task to be cut is named.

**The sentence for the board.** "December will probably end outside the rule for the balance, for the second time in three months. We can reduce that chance by switching the copy on on the 26th, with the risk of showing an out-of-date balance. We prefer to protect the Christmas payments and hand in the plan in January. The decision is yours, by Wednesday."

**Criteria, from 0 to 10.** Works out tolerance and repetition (2). Treats the copy in terms of freshness, and not only of speed (2). Refuses the reduction by name and offers a criterion equal for all (2). Protects the payments week (1). Remembers the reporting (1). Treats tiredness as part of the plan (1). Gives the board a probability, and not a promise (1). Two points are lost for writing "ensure compliance" without showing the sum.
:::

## On Monday: a single number, translated to the end
Choose **one** regulated number that your team repeats from memory. Set aside an hour, with someone from the department responsible for the rule.

1. Open the official text. Is the version the one on the dashboard?
2. Read the paragraph before and the one after. What is left out of the count? Who measures?
3. Fill in the four inner parts: house target, part, owner and signal. Which was left blank?
4. Work out the chance of passing the month with today's performance.
5. Ask: "what has the other side built on top of this number?".

If the third line has a blank, that is the finding of the day. A missing owner explains more delays than a slow server.

## A research project that fits in one semester
**Question.** Among participants in Brazil's Open Finance, do those close to the speed limit aim at the limit?

**Method.** If each institution were trying to be fast, the daily percentiles would be spread with no mark at all at 1,500 ms. If many aimed at the limit, there would be a build-up right below it and a gap right above. Compare the number of days in narrow bands on both sides, with a false limit, such as 1,300 ms, as a control.

**Data.** The monitoring manual requires performance to be published by institution, with the option of downloading the data [@in706, section 4.1]. The first step is to check which fields really are available, and since when. This lesson did not download them.

**Threats to validity.** The percentile is reported by the participants themselves. A build-up may come from good engineering, with an alarm at 1,500, and not from ill will. And daily data may not be public, which moves the question to the month.

# lembrar
## What is firm and what is a bet
How far we read. Of the 20 works and rules in this lesson, four were read only as abstracts: the two economic models about competitors, the queueing mechanism and the automatic translation of laws. The rules were opened at the source, in the sections cited.

| Statement | Strength | What it rests on |
|---|---|---|
| The shared balance may be, at most, 5 minutes behind the bank's channels | high | text of the Central Bank's resolution |
| Aiming at the minimum fails often | proved | theorem in this lesson, with independent days |
| Any month tolerates three bad days for speed | proved | the manual's rounding rule |
| The limits per minute and per customer cross | high | sum on the manual's bands, with queries spread evenly |
| Preferring your own app in the data queue is forbidden | in doubt | the rule speaks of participants; the reading belongs to the legal team |
| Access at a regulated price creates an interest in worsening delivery | medium | economic models from other sectors, read as abstracts |
| A queue by type of request treats everyone alike | it depends | needs a measure by origin, every month |

## What is in dispute
::: debate Does publishing performance by name help or distort?
The Brazilian regulator chose transparency: indicators by institution, open, with the best and the worst highlighted. The argument is that reputation moves those whom a letter does not. It also lets those who consume choose better whom to count on.

The other side points out that a public indicator becomes a target, and that a small institution, with few calls, looks bad by chance. Both may be true on the same dashboard. A middle way is to publish, next to the number, how many calls produced it.
:::

::: debate Should mandatory access have a price?
Today payment initiation admits no reimbursement between institutions, and data has a free allowance. For one school, being free is what makes competition exist: any price would be used as a wall. For another, someone who receives nothing for the service has every reason to do it badly, and the regulator is condemned to watching seconds.

The model by Beard and colleagues feeds the second position without settling it, because it describes the incentive, and comparing what society loses in each arrangement is another question [@beard2001]. What would decide it is measurement: is the quality of delivery worse in the free calls than in the paid ones, within the same institution?
:::

::: debate One number for everyone?
The speed limit is the same for the largest bank and for the cooperative that joined of its own accord. Equality protects the consumer, who knows nothing of the other side. It also asks a proportionally greater effort of the small. For Pix, the choice was different: the availability target varies with size [@bcbtempos, p. 19]. The same regulator decided both ways, in different systems, and that is a good way to start a conversation.
:::

## Open problems, and how to investigate each
::: aberto How do you measure an obstacle without a number?
Screens, time and words can be counted. The effect on a person's decision, not so well. *Method:* compare, at random, two wordings of the same confirmation screen, and measure completion **and** understanding, with a question afterwards. *Threat:* the text that converts most may be the one that explains least. Measuring only completion would reward the worst.
:::

::: aberto How much of the time belongs to the network?
The official number includes a stretch with no owner. *Method:* with the matched records of provider and consumer, work out the difference by pair of institutions and by hour. *Threat:* different clocks. The difference between durations, measured in each house, gets round the problem; that between times of day does not.
:::

::: aberto Does the right reserve change when bad days move together?
Our sum assumes independent days, and closing refutes it. *Method:* with a year of daily percentiles, compare the number of failed months with the number predicted by independence. *Threat:* a year has twelve months. Many APIs are needed, and they fail together.
:::

## What would make this lesson change
A new version of the API manual. Version 7.0 is from May 2025, and the note that comes with it already described growing demand. The traffic numbers are the first candidates.

A statement by the Central Bank, or by the Open Finance governance body, on preference for the bank's own app in data queries. We looked in the resolution and in the manuals cited and found no sentence that settles it. If there is one in a guide we did not read, the "in doubt" row of the table changes.

And a study with Brazilian data showing no difference between the delivery of those who are losing customers and of those who are gaining them. In that case, the economic part of this lesson would be a good theory in the wrong place.

## Five questions to take with you
1. Of our regulated numbers, which have an owner, a reserve and a reason in writing?
2. What is our copy's worst lag of the month, and who sees it?
3. How many bad days has our next month already spent before it begins?
4. If the other bank could see our queue from the inside, what would it ask?
5. Which article has changed since the last time we opened the text?
