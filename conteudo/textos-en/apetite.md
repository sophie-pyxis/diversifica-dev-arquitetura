# ideia
## Four words that the minutes treat as one
The first pass used two terms, appetite and tolerance. Anyone who reads the official documents meets two more. The Financial Stability Board, known as the FSB, brings together financial authorities from several countries. In 2013 it published principles for banks and opened the text with an admission: the terms vary between countries and even inside one institution. So it fixed a vocabulary [@fsb2013, p. 2-3].

| Word | Question it answers | In the backups at Alameda |
|---|---|---|
| Capacity | How much can we bear before we break an obligation? | After a certain number of hours without data, the bank cannot rebuild the statements |
| Appetite | How much do we want to accept to get where we are going? | Almost nothing in keeping data safe |
| Limit | Which number may each area not pass? | 24 hours per system |
| Profile | How much are we running today? | 6, 20, 30 and 70 hours |

The four are different in kind. Capacity is a **fact** about the organisation, though a hard one to measure. Appetite is a **choice**. The limit is a **translation** of the choice for one place. The profile is a **measure**. Most arguments about appetite mix choice with fact: someone defends what the bank *wants* by pointing to what the bank *can bear*, or the other way round.

The FSB places appetite inside capacity [@fsb2013, p. 3]. The distance between the two is the slack. An organisation with no slack finds out where its real ceiling is on the day of the accident.

```svg alt="Four stacked boxes: capacity, a fact; appetite, a choice; limit, a translation; profile, a measure" legenda="Read from top to bottom. Only the second box is decided by will. The last one is compared with the third every Wednesday."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="14" width="244" height="54" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="136" y="36" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">capacity</text><text x="136" y="57" font-size="15" text-anchor="middle" fill="#b9c5d2">96 h: statements are lost</text><text x="272" y="46" font-size="15" text-anchor="start" fill="#e6edf3">a fact</text><path d="M136 68V76" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="78" width="244" height="54" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="136" y="100" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">appetite of the bank</text><text x="136" y="121" font-size="15" text-anchor="middle" fill="#b9c5d2">lose almost nothing</text><text x="272" y="110" font-size="15" text-anchor="start" fill="#e6edf3">a choice</text><path d="M136 132V140" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="142" width="244" height="54" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="136" y="164" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">limit per system</text><text x="136" y="185" font-size="15" text-anchor="middle" fill="#b9c5d2">24 h</text><text x="272" y="174" font-size="15" text-anchor="start" fill="#e6edf3">a translation</text><path d="M136 196V204" stroke="#94a3b8" stroke-width="2.5"/><rect x="14" y="206" width="244" height="54" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="136" y="228" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">profile today</text><text x="136" y="249" font-size="15" text-anchor="middle" fill="#b9c5d2">cards 6 h, billing 70 h</text><text x="272" y="238" font-size="15" text-anchor="start" fill="#e6edf3">a measure</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#a9b7c6">The numbers are invented.</text></svg>
```

Notice what is missing from the list. The FSB says in a note that appetite, tolerance and limit are used with slightly different meanings by different authors, and that it chose to keep two, appetite and limit [@fsb2013, p. 3]. The word **tolerance**, the one meetings repeat most, was left out for being too ambiguous.

::: definicao The terms, in this lesson
**Appetite** is the choice, made by whoever answers for the organisation, of how much and what kind of risk to accept to reach an objective. **Tolerance** is that choice written as a number and a rule of measurement, for one case. **Capacity** is the point where an obligation stops being met, whether the organisation wants it or not. **Profile** is the risk that exists today.
:::

## The word tolerance changes meaning from one guide to the next
An example from NIST, the standards institute of the United States, makes the pair very clear. Appetite: email will be available for the large majority of the day. Tolerance: email will not be down for more than five minutes during core hours [@nist8286, p. 7]. The second sentence is narrower, and you can tell whether it was met.

The same document keeps three meanings on one page. In general, tolerance is the readiness to carry the risk that is left after the response. For federal bodies, it is the acceptable variation in performance around an objective. And an earlier guide from the same institute used a single word for both ideas [@nist8286, p. 7].

There is a fourth use, with the opposite effect. Marshall, Ojiako and Chipulu, three management researchers, record that the British institute of risk managers treated tolerance as **what the organisation can afford to lose** [@marshall2019, p. 14]. That is close to the FSB's capacity. In this reading, tolerance sits *above* appetite. In the NIST reading, it is a cut *inside* it.

And there is a fifth, born in the rules about services that must not stop. The British banking supervisor, in a text first published in March 2021, requires each important service to have an **impact tolerance**: the largest disruption that can be borne, measured in time. It sits at the point beyond which the firm, or the financial system, would be in danger. And it comes with an instruction that reverses the usual habit: assume that the disruption **will** happen, and leave out its cause and its probability [@pra2022, items 3.1 to 3.5]. The Basel Committee, in the same month, gave the name tolerance for disruption to the amount that a bank **is willing to accept** under severe but plausible scenarios [@bcbs2021, p. 3]. One text speaks of what can be borne, and the other of what is accepted.

For the backups at Alameda, the two questions give different numbers. "How often do we accept going past 24 hours?" is appetite, and depends on the chance. "If payroll vanishes today, how many hours until someone goes without wages?" is impact, and the chance does not enter the sum. An exception changes the first answer and never the second. So the request has to bring both. This reading belongs to the lesson.

The practical confusion is serious. If the director hears "a 24-hour tolerance" as the point where the bank breaks, she thinks 23 hours is living on the edge. If the team hears it as a routine target, it thinks 23 hours is normal. Both read the same dashboard and go to bed with different fears.

In the Brazilian public sector the definition is short. A joint instruction from 2016, by the planning ministry of the time and the federal comptroller, calls appetite the level of risk that the organisation is willing to accept [@incgu2016, p. 1]. It says nothing there about measurement, term or exception.

Guides do not stand still either. The British government published a separate note on appetite in 2020, replaced it in 2021 and withdrew it from the official page on 29 July 2026, along with three other documents, because they were out of date [@orangepagina2026]. Plenty of internal policies around the world still copy the wording of that note. The way out is to write the definition next to the number, and not to trust the word to carry it.

## Can a company have an appetite?
The word is a metaphor, and a metaphor pushes thought in a direction. Marshall and colleagues point to a category error: people have an appetite for a reward, and risk is not the reward. It is what you pay, or run, to get there. Someone who reads "our appetite should go up" may end up looking for risk as if it were worth something in itself [@marshall2019, p. 4-5].

Try it on the case in this lesson. Nobody at Banco Alameda is hungry to lose data. What exists is a wish not to pay for a backup every hour, not to stop the system at night, to launch a product sooner. The risk is the shadow of those wishes. An honest appetite statement names both halves: **we accept losing up to 24 hours of records in order not to pay for continuous backup on systems that can be rebuilt**. Take away the second half and nobody will know when the choice stopped being worthwhile.

Michael Power, a professor of accounting in London, was harsher. In the abstract of a 2009 essay, he links an impoverished notion of appetite to the intellectual failure behind the financial crisis. He proposes to see it as the consequence of a living process in the organisation, which involves values as much as measures [@power2009]. Terje Aven, a Norwegian researcher in risk analysis, recognises that some would rather do without the term. He argues that, suitably interpreted, it has a role in management, and that some perspectives on risk support it and others do not [@aven2013]. We read only the abstracts of these two.

The psychology of decision making brings an awkward fact for all three. James March and Zur Shapira reviewed studies of executives and found people who were rather insensitive to estimates of probability, very attentive to performance targets and convinced that taking risks and gambling are different things [@march1987]. Here too we read the abstract. If that is right, the phrase "moderate appetite" arrives in a head that is looking at the quarterly target.

::: debate Thermostat or conversation
**Thermostat.** Appetite is a point set from above. Sensors measure the profile, and the system corrects. It works well when the measure is good and the risk is familiar: the age of a backup, the amount lent to a single client.

**Conversation.** Appetite is the provisional result of a negotiation about what is worth protecting. It works when the measure is weak: reputation, conduct, harm to people.

The position of this lesson is that you choose risk by risk. The expensive mistake is to use the thermostat where there is no thermometer, and the conversation where the number has been on the screen for 70 hours.
:::

## What an exception is, and what only looks like one
Daily speech calls "exception" things that need different answers.

| Situation | What happened | Who needs to act |
|---|---|---|
| Breach | The limit was passed and nobody decided it | Whoever operates, today |
| Exception | The limit was passed by decision, with a measure, an owner and an end | The owner, until the date |
| Planned margin | The rule itself already allows some failure | Nobody, while it fits. This is the error budget, in [aula:slo] |
| Recorded technical deviation | The design departs from the house standard, with a reason and a term | The team. The subject of [aula:dividaregistro] |
| Permanent acceptance | The house decides to live with the risk | Whoever has the authority, and the written rule changes. See [aula:alcada] |
| Authorised experiment | Rules suspended in order to learn, with a group and a duration | Whoever authorised it |
| Legal obligation not met | A law was broken | No internal exception can settle it |

The last line matters most. An organisation can only open an exception to a rule that is its own.

::: definicao Exception, in this lesson
An authorisation **for one case**, given **by someone who may give it**, that allows staying outside a limit **for a time**, **under conditions** that reduce the harm, and that **expires on its own**. If the case is missing, it is a change of rule. If the authority is missing, it is a breach. If the time is missing, it is a hidden change of rule. If the conditions are missing, it is resignation.
:::

## The end date changes who has to move
Why does the date matter so much, if an endless exception can also be cancelled at any moment? The clearest answer came from law. Jacob Gersen studied temporary statutes, the ones that carry in their own text the day they lose effect. Between a temporary and a permanent law, he says, the only formal difference is the **default rule**: what happens if nobody does anything. The permanent one goes on. The temporary one ends [@gersen2007, p. 247, 261].

It looks like little. But acting has a cost: gathering people, persuading, voting. With that cost, the side that has to move tends to lose. An exception with a date forces *the people who want it* to come back and ask. An exception without one forces *the people who fear it* to find the subject, gather evidence and face what has already become a habit.

Gersen traces the idea to Alexander Hamilton, who defended, in the debates over the American Constitution, the two-year limit on money for the army. The term would force legislators to deliberate again and give those who disagreed an occasion to speak [@gersen2007, p. 251]. Those are the two services that 30 April does for payroll.

Gersen himself warns that Hamilton's claim is plausible and not proven. The term can also relax the scrutiny on the way in, because "it is only for a while", and the scrutiny at renewal, because "we approved it before" [@gersen2007, p. 252].

Brazil has an example written into its Constitution. In 1996 an amendment allowed a **provisional** contribution on financial transactions, the CPMF, to be charged for no more than two years. In 1999 another extended it by 36 months. In 2002 the term moved to 31 December 2004. In 2003, to 31 December 2007 [@adct, arts. 74, 75, 84 and 90]. The word provisional never left the name. This lesson does not judge the tax. What matters is the form: the term did not stop two years from turning into about ten, and it **forced the country to vote each time**. The text in force has no extension after that date.

Brazilian law also has the exception well designed. Complementary Law 182, from 2021, lets a regulator suspend rules of its own so that a group of companies can test something new, with a temporary authorisation. The body has to define in advance how it chooses who enters, the duration and scope of the suspension and which rules are suspended [@lc182, arts. 2 and 11]. Case, time and condition, in the order of our definition. And it can only set aside rules **within its own remit**.

# imagine
## What the boat trip gets right and what it hides
The scene is right on three points. The appetite comes before the wind table: the family decided *that it likes the sea*, and only then discussed numbers. The limit was agreed on land, calmly, and not on the quay with the relative waiting. And the exception has a body: one person, one life jacket, one radio, one hour.

It misleads on four.

**The sea warns you, and many risks do not.** You feel the wind on your face. Billing at Banco Alameda went 70 hours without a backup, and nothing changed on the customers' screens. Where the risk does not hurt, the limit only exists if someone measures it.

**The one who decides is in the boat.** The uncle accepts a risk to his own body. In payroll, Rute signs, and the person who may go without wages is someone else. When those who accept and those who suffer are different people, the signature is worth less as consent, and the protection has to be worth more.

**There is only one uncle.** A family opens one exception a year. A bank opens four a month, and they meet: the same late supplier holds up three at once. The danger of exceptions is in the sum, and nobody sees the sum from the quay.

**The clock is public.** At 4 pm the whole family looks out to sea. In a company, the return time sits in a field in some system. If nobody is told, the date passes in silence, and the silence looks exactly like success.

A better image for renewal is the **repeat prescription**. The medicine may be good, and the prescription still runs out. Someone who needs to go on returns to the surgery, says how they have been and is examined again. The expiry is what guarantees the appointment.

# preveja
## Each week without a disaster looks like proof
Go back to payroll. It spends 30 hours without a backup and nothing happens. The next week, nothing happens again. In April someone will say in all sincerity: "it has been like this for weeks and never gave trouble". What is that sentence worth?

Robin Dillon, Catherine Tinsley and Edward Rogers built a test for a version of it. They wrote the case of a space mission run by a manager called Chris, based on two NASA projects. Chris skips a review for lack of time and does not investigate an unlikely problem. The text was the same up to the ending, which had three versions: everything works; the defect appears and spares the mission only by luck; the defect destroys the mission. The readers were 24 NASA managers, 95 MBA students and a group of undergraduates, and they gave marks from 1 to 7 [@dillon2006, p. 11-14].

| End of the story | Mean mark for Chris's decision making |
|---|---|
| It worked | 4.7 |
| Escaped by luck | 4.4 |
| Failed | 3.8 |

The decisions were the same. The one who escaped by luck got a mark close to that of the one who succeeded, with no statistical difference, and better than that of the one who failed [@dillon2006, p. 16-17]. The pattern was the same among experienced managers and students [@dillon2006, p. 15]. It is a conference paper, with a single case and marks on paper, and not a decision with consequences. Two years later, the first two authors published experiments in which knowing about a near miss led people to the *riskier* choice, because the risk felt smaller [@dillon2008]. We read the abstract of that second one.

Now the sum. If there was no failure in $n$ independent periods, what is the highest chance per period that still fits what was seen? With 95% confidence, it is $1 - 0.05^{1/n}$.

| Periods without failure | Chance of failure per period that still fits |
|---|---|
| 3 | up to 63% |
| 6 | up to 39% |
| 12 | up to 22% |
| 52 | up to 5.6% |

Twelve quiet nights fit a risk of one failure in every five nights. Experience only speaks loudly when it is long. The derivation of the formula is in [aula:risco]. What matters here is the use: **"it never gave trouble" is a renewal argument that is almost never as big as it looks**.

## Nobody watches what was born to be short-lived
Ask someone to predict how long a provisional solution lasts. The answer tends to be the term written on it. Programmers leave a trail that lets us check: comments in the code where they admit to a patch, of the "fix later" kind. They are an exception with a confession and no date.

Jiakun Liu and colleagues followed those comments in seven open machine learning projects. About 67% had been removed. Among the removed ones, half were gone within periods from 9 to 95 days, depending on the project. An earlier study that they cite had found 74% removed and medians from 18 to 173 days in other programs [@liu2021, p. 36].

Read the numbers from both sides. The provisional *can* end fast, and in many cases it does. And about one in three, or one in four, was still there when the researchers looked. The median of the removed ones hides those that stayed: a report that says "our exceptions last 40 days on average" may be counting only the ones that ended.

::: limite What this data does not prove
A comment in code is not a risk exception. Removing the text does not guarantee that the defect was fixed either. We use the study for want of something better: in this search, we did not find an open study that followed companies' risk exceptions from request to closure. The problem returns in "To remember".
:::

There is a way to predict better, and it needs no psychology. Instead of asking "how long will *this one* last?", look at the ten previous exceptions in the same house and count how many ended on their first date. If three did, the honest chance for this one starts at 30%, however convincing the plan. The technical name is reference class, and the subject has its own lesson, in [aula:previsao].

## People who deviate tend to have good reasons
The third wrong prediction is about people. We imagine that limits are broken by the careless. John Banja, who researches ethics in health care at Emory University, gathered the justifications that appear when hospital teams abandon a rule: the rule is silly and slows us down; the person did not know it or did not understand what it was for; the work itself gets in the way of complying; I am breaking the rule for the patient's good; the rule does not apply to me, you can trust me; and those who saw it are afraid to speak [@banja2010].

The name of the phenomenon is **normalisation of deviance**. It comes from the sociologist Diane Vaughan, who studied NASA. A repeated deviation stops being seen as one. Whoever arrives later learns the deviation as if it were the rule.

Compare that with the Wednesday meeting. Nobody there wanted to lose data. Someone suggested 72 hours to solve a problem for everyone. Banja's text is a synthesis with examples, and not a study that counts frequencies. It serves as a list of what to listen for: when one of those sentences turns up in a renewal request, the conversation has left risk and moved to habit.

# rodar
## The chance of renewal decides more than the term
Rute was given 51 days. The archive was given 90, and then 90, and then 90. The term written on each sheet says little about the life of the exception. What decides is how readily it is renewed.

Call the term $T$ and the chance of renewal at each expiry $r$, the same every time. The exception lives the first period for certain, the second with chance $r$, the third with chance $r^2$. The mean life is the sum:

$$ T(1 + r + r^2 + \cdots) = \frac{T}{1-r} $$

With $r = 80\%$ and a 90-day term, the mean is 450 days. **The paper says three months, and life says fifteen.** If the rule allows at most one renewal, the sum stops at the second term: $T(1+r)$, or 162 days. The program compares the two houses. Four new exceptions enter each month, and the numbers are invented.

```python rodar
def life(term, renew, most):
    chance, days, line = 1.0, 0.0, []
    for n in range(most):
        days += chance * term
        line.append(chance)
        chance *= renew
    return days, line


def long(term, renew, most, cut):
    n = 0
    while n < most and (n + 1) * term <= cut:
        n += 1
    return 0.0 if n >= most else renew**n


print("renews  cap  lasts (days)  over 180  open")
for renew in (0.0, 0.5, 0.8, 0.9):
    for cap in (2, 200):
        days, _ = life(90, renew, cap)
        p = long(90, renew, cap, 180)
        name = "2" if cap == 2 else "none"
        still = 4 * days / 30
        print(f"{renew:6.0%}  {name:>4}  {days:11.0f}  {p:8.0%}  {still:4.0f}")
```

Read the last column. It uses Little's law, explained in [aula:littleproc]: what is open is what enters per month times how long it stays. With 80% renewals and no cap, the house lives with 60 exceptions at once. With a cap of one renewal, there are 22. **The inflow is the same, four a month.** A team that complains about "too many exceptions" tends to try approving fewer. The number shows another lever, the way out.

The model assumes that $r$ does not change. In life it tends to rise: whoever has renewed twice has more habit and less embarrassment. Or it falls, when the fix is almost ready. Measure before you believe. The sum needs two numbers that nearly every house has and few look at: how many expired this year, and how many of those were renewed.

## Ten small risks make a large one
Each exception was approved by looking at itself. Suppose each has a 2% chance of causing serious harm in a month. It looks like little. With ten open, and if none influences another, the chance of at least one harm in the month is $1 - 0.98^{10} \approx 18\%$. In three months, $1 - 0.98^{30} \approx 45\%$.

Nobody approved 45%. They approved 2%, ten times.

The sum also runs backwards. If the board accepts at most 5% a month, all together, how many exceptions of 2% fit? You need $0.98^n \ge 0.95$, and that gives $n \le 2.5$. **Two** fit. The appetite, spoken aloud as "5% a month", has become a number of places.

Independence is the assumption that misleads most. Imagine that all ten depend on the same late supplier. If it goes under, all ten fail together. The chance of *some* harm falls, perhaps to about 2%. The size of the harm, in exchange, is ten times larger. For every list of exceptions, ask a question that case-by-case approval never asks: **what would bring down several of them on the same day?** Risks that fall together continue in [aula:registrorisco].

## Time outside does not measure it all: count the distance too
Which exception weighs more, payroll, with 51 days, or billing, with seven? By the date, payroll. The second measure is missing: *how far* each one stays beyond the limit.

Payroll reaches 30 hours and the limit is 24. That is 6 hours of excess, at the worst moment of the day. Over 51 days, $6 \times 51 = 306$ hour-days.

Billing is stopped at 70 and gets worse every hour. The excess starts at 46 and, in seven days, reaches 214. The mean is 130. Over seven days, $130 \times 7 = 910$ hour-days.

```svg alt="Area chart: billing is a narrow tower from 46 to 214 hours over 7 days, and payroll is a low band of 6 hours over 51 days" legenda="Compare the areas, not the widths. The exception that is shorter on the calendar is three times larger."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M50 230H384M50 230V34" stroke="#94a3b8" stroke-width="2"/><rect x="50.0" y="224.9" width="326.4" height="5.1" fill="#c084fc"/><path d="M50.0 230.0V190.9L94.8 48.1V230.0z" fill="#fb8b8b" fill-opacity=".85"/><text x="108" y="70" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">billing: 7 days</text><text x="108" y="92" font-size="15" text-anchor="start" fill="#e6edf3">910 hour-days</text><text x="376" y="190" font-size="16" text-anchor="end" fill="#c084fc" font-weight="700">payroll: 51 days</text><text x="376" y="212" font-size="15" text-anchor="end" fill="#e6edf3">306 hour-days</text><text x="54" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">hours beyond the 24-hour limit</text><text x="42" y="54.099999999999994" font-size="15" text-anchor="end" fill="#a9b7c6">214</text><text x="42" y="195.9" font-size="15" text-anchor="end" fill="#a9b7c6">46</text><text x="94.80000000000001" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="376.40000000000003" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">51</text><text x="210" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">days of exception</text></svg>
```

**The short exception weighs three times the long one.** That is why the "seven days" option was honest only for someone who saw the 238 hours. A well-written exception has two limits: until when, and up to how much. If the age of the payroll backup passes 36 hours, for example, the authorisation falls that day, with April still far off.

The hour-day unit belongs to this lesson. It treats one more hour as equally bad at any point, which is false when there is a cliff: on the day the backup becomes older than the last data anyone can rebuild by hand, the harm jumps. If your organisation knows where that point is, it is worth more than the area.

## Where to paint the amber band
Alameda warns at 12 hours and stops at 24. Where did the 12 come from? In most houses, from the middle. There is a better way.

The warning exists to give time. So start from the time the fix takes and walk backwards. If the measure worsens at a speed $v$ and fixing it takes a time $t$, the warning has to ring at

$$ A = L - v\,t - m $$

with $L$ the limit and $m$ some slack for the normal swing of the measure. The insurance backup is at 20 hours. Suppose the delay grows by 2 hours a week and the fix takes three weeks. With no slack, the warning should ring at $24 - 6 = 18$ hours. With 2 hours of slack, at 16. Insurance has already passed both. "It still fits within the limit" was right as a state and wrong as a comfort: **two weeks to the limit, three to fix it**.

The formula is the same as a stock reorder point: you order rice before it runs out, according to consumption and delivery time. It shows two mistakes. Amber too close to red warns when it no longer helps. Amber too wide lights up every day, and nobody looks any more.

## The provisional measure fails too, and in silence
Rute's exception leans on a copy made by hand on pay nights. Who guarantees that it works? A failed copy gives no warning. The review date, 7 April, exists for that, and you can work out what it buys.

Suppose the provisional measure has a 5% chance of stopping in each week, unnoticed, and is only checked every $\tau$ weeks. With $\lambda$ for that rate, the share of time without protection is

$$ 1 - \frac{1 - e^{-\lambda \tau}}{\lambda \tau} \approx \frac{\lambda \tau}{2} $$

| Check | Time unprotected, on average |
|---|---|
| Every week | 2.5% |
| Every two weeks | 4.8% |
| Once, after seven weeks | 15.6% |

The approximation says it all: on average, the failure is found in the middle of the interval. **A single review near the end protects little.** Prefer short checks of the provisional measure and one review of the exception. They are two questions: "did last night's copy open?" and "do we still need this?".

## The meeting, now with five columns
With what you have seen, the Wednesday sheet gains three new questions and still fits on one screen.

| System | Today | Speed | Days to the limit | Exception |
|---|---|---|---|---|
| Cards | 6 h | steady | none in sight | no |
| Insurance | 20 h | +2 h a week | 14 | no, and the fix takes 21 |
| Payroll | 30 h | steady | passed | Rute, until 30 April, cap of 36 h |
| Billing | 70 h | +24 h a day | passed | no |

In the old version, insurance was a warning. In this one, it is the second item on the agenda. The rule is the same. What changed is what we ask of the number.

# linhas
## The Brazilian rule expects exceptions and asks for a trail
Banks and other institutions covered by Resolution 4,557 of the National Monetary Council, the body that sets the rules for Brazilian banks, must write the appetite in a document of its own, the risk appetite statement, known as the RAS. We checked the wording on the central bank's site on 28 December 2026. Four provisions speak directly to the Wednesday sheet.

| Provision | What it asks | What it changes in practice |
|---|---|---|
| Art. 5, § 1 | Consider the types and levels of risk, the capacity to manage, the objectives and the competitive and regulatory conditions | Appetite without the capacity to **manage** is a wish. Someone who does not measure the age of the backup cannot say they accept 24 hours |
| Art. 7, II | Processes to track and report in good time the exceptions to policies, limits and appetite levels | Rute's exception has to appear in some report |
| Art. 7, § 1, I | Policies that provide for the necessary authorisations and for action by the executive board and, where applicable, the board of directors | The rule for exceptions is written **before** the first request |
| Art. 48, I and VI | The board of directors sets and reviews the appetite levels and, when necessary, authorises exceptions | The top chooses the appetite and answers for the holes in it too |

The rule treats the exception as a normal part of the life of a bank [@cmn4557, arts. 5, 7 and 48]. It does not ban it or pretend that it does not exist. In the passages we read, it does not require an end date for each exception either. It asks for tracking, timely reporting and appropriate action. **The term, the cap and the count of renewals are for the house to design.** That is where this lesson works.

The FSB adds two cautions that serve any organisation. A limit should not come only from comparison with competitors, nor repeat the regulator's minimum for convenience [@fsb2013, p. 7]. And the board should not *rubber-stamp* what it received: boards that approve the statement tend to understand it better than those that receive it for information [@fsb2013, p. 8].

::: limite This is not legal advice
The resolution has rules by size and type of institution, and has been amended several times. Before applying it, read the text in force with the legal and risk teams of your organisation.
:::

## Aviation has written the exception that IT is still looking for
A commercial aircraft flies with broken parts. Not all of them, and not in any way at all. There is a **minimum equipment list**, the MEL, that says item by item what may be out of service, for how long and under which conditions. It is a mature system of exceptions, and the Brazilian agency, ANAC, describes it in a [public instruction](https://www.anac.gov.br/assuntos/legislacao/legislacao-1/boletim-de-pessoal/2021/35/anexo-ii-is-no-91-012-revisao-a).

We read Revision A, in force since 1 October 2021. A template from the agency itself already cites a Revision C, from August 2025, which we could not open. Read what follows as a lesson in design, and not as today's rule. One piece was checked on a page updated on 18 December 2026: the extension still needs prior approval, item by item [@anac91012].

Each item receives a category with a repair term. In B, it is three consecutive days; in C, ten; in D, 120. In A, the term is written on the item itself [@anac91012, p. 14]. The manager in a hurry does not choose the term: it depends **on what broke**, and it was decided earlier, by whoever designed it.

Around this there are six rules worth gold outside the hangar.

1. **You renew once, and for no more than the same term.** Only categories B and C allow an extension. A and D do not [@anac91012, p. 35].
2. **After expiry, there is no extension.** Whoever let the date pass repairs or stays on the ground. The request should arrive, preferably, three working days before [@anac91012, p. 35].
3. **Whoever renews proves they tried.** If a part was missing, show the purchase order made soon after the failure and the supplier's answer. If the stock failed, show also what was corrected in stock control [@anac91012, p. 35-36].
4. **A defect that comes back gets no new term.** If the item fails again within 24 hours or two flights, the clock counts from the first failure [@anac91012, p. 34].
5. **The list does not add up for you.** With several items out, you have to assess how they relate and the load on the crew, because the list did not consider it [@anac91012, p. 33].
6. **Whoever runs the risk may refuse.** The pilot in command decides whether to accept the flight, even with everything allowed by the list [@anac91012, p. 33].

Put Alameda's billing in front of those rules. Rule 4 hurts most: the team redoes the backup, it fails the next day and someone opens a *new* request, with seven *new* days. The dashboard shows two short exceptions. Aviation would show a single one, expired.

Rule 6 is the one most often missing. In a company, which role can say "with these items open, today we do not go", without asking leave from whoever made the promise to the client?

::: limite Where the comparison stops
Aviation has standard parts, a maker that knows each failure, decades of data and an inspector. A technology team invents one-off systems. Copying the 120 days would be foolish. You can copy the **form**: categories written in advance, one renewal, proof of effort, a clock that does not reset, a sum that is assessed, a right to refuse.
:::

## Making the request painful is the worst price
Many houses fight exceptions with annoyance: a twelve-screen form, three committees. The intention is good. If asking has a cost, only those in need will ask. A small model shows what is gained and what is lost.

Call $b$ the real benefit of staying outside the limit, for the house, and $h$ the expected harm, also for the house. The exception is worthwhile when $b > h$. But whoever asks sees a little more benefit than exists, because of their target and their client. Call that extra $k$. And call $c$ the effort of asking. Suppose every request is approved. The person asks when $b + k - c > h$, that is, when $b$ passes

$$ b^* = h - k + c $$

With no effort at all, $c = 0$, and they ask too much: cases with $b$ between $h-k$ and $h$ come in. With $c = k$, the cut is exact: only those who should ask do. It looks perfect. One thing is missing: **the effort is a cost too**. The hours spent on the form protect nobody. The gain for the house, with $f$ the density and $F$ the distribution of $b$, up to a maximum $B$, is

$$ W(c) = \int_{b^*}^{B} (b - h - c)\, f(b)\, db $$

::: teorema When it pays to make asking harder
Raising the effort a little improves the result if, and only if, $k \cdot \dfrac{f(b^*)}{1 - F(b^*)} > 1$.
:::

::: demonstracao
Differentiate $W$ with respect to $c$. The lower limit $b^*$ grows by the same amount as $c$, so the derivative has two pieces. The first comes from the limit: $-(b^* - h - c) f(b^*)$. As $b^* - h - c = -k$, it equals $k f(b^*)$. It is the gain from keeping out the bad requests at the margin. The second comes from inside the integral: $-\int_{b^*}^{B} f(b)\,db = -(1 - F(b^*))$. It is the extra effort of **everyone** who still asks. The sum is positive exactly when $k f(b^*) > 1 - F(b^*)$. Divide by $1 - F(b^*)$, which is positive as long as someone asks.
:::

Put in invented numbers, in thousands of pounds. The benefit can be any value from 0 to 100, with equal chance. The harm is 60, and the hurry of whoever asks is worth 20.

```svg alt="Bars of mean gain: knowing everything 8; checking 7.2; asking with no effort 6; half a form 2.5; exact form 0; banning 0" legenda="The top bar is the ideal nobody reaches. The form that selects perfectly ties with a ban, because it spends all that it gains."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="140" y="39" font-size="15" text-anchor="end" fill="#e6edf3">knowing everything</text><rect x="150" y="22" width="200" height="24" rx="4" fill="#94a3b8"/><text x="358" y="40" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">8</text><text x="140" y="77" font-size="15" text-anchor="end" fill="#e6edf3">checking</text><rect x="150" y="60" width="180" height="24" rx="4" fill="#34d399"/><text x="338.0" y="78" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">7.2</text><text x="140" y="115" font-size="15" text-anchor="end" fill="#e6edf3">no effort</text><rect x="150" y="98" width="150" height="24" rx="4" fill="#6aaeff"/><text x="308" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">6</text><text x="140" y="153" font-size="15" text-anchor="end" fill="#e6edf3">half a form</text><rect x="150" y="136" width="62" height="24" rx="4" fill="#facc15"/><text x="220.5" y="154" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2.5</text><text x="140" y="191" font-size="15" text-anchor="end" fill="#e6edf3">exact form</text><rect x="150" y="174" width="3" height="24" rx="4" fill="#fb8b8b"/><text x="161" y="192" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">0</text><text x="140" y="229" font-size="15" text-anchor="end" fill="#e6edf3">banning</text><rect x="150" y="212" width="3" height="24" rx="4" fill="#fb8b8b"/><text x="161" y="230" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">0</text><text x="200" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">mean gain per case, in £ thousand</text></svg>
```

The form that filters **perfectly**, $c = 20$, delivers a result of zero: everything it gains in selection it burns in work. It is the same as banning every exception. The form cut in half, $c = 10$, yields 2.5. Letting people ask with no effort yields 6. And having someone who **checks** each request, at a cost of 2 per request, yields 7.2, if everyone knows that a bad request will be refused.

With this distribution, the curve $W$ is convex: the second derivative is $f(b^*) > 0$. The best point is always at one of the ends, to allow or to ban, and never in the bureaucratic middle. Banning wins when the hurry $k$ passes 40, which is the distance between the harm and the largest possible benefit. If benefits have a long tail, with a few enormous cases among many small ones, the middle can become the best again.

The lesson for Monday fits in one sentence. **Charge whoever asks something that reduces the harm or informs the decision, and nothing that only tires.** Rute's manual copy reduces the harm. Aviation's purchase order informs. The twelfth screen does neither. The model and the numbers belong to this lesson.

## Why a hard limit sometimes wins
If each exception can be good, why not give freedom and trust people's judgement? Because whoever judges in the moment is under the temptation of the moment. Economists have a name for this, **commitment versus flexibility**, and a well-known result.

Manuel Amador, Iván Werning and George-Marios Angeletos studied someone who knows two things about their own future: they will receive information they do not have today, and they will be tempted to spend too much. What is worth agreeing in advance? Tying everything down throws the information away. Letting everything loose hands the decision to temptation. They show that the best arrangement always treats the extreme cases as a block: beyond a certain point, everyone gets the same answer, because there the request no longer informs, it only presses. And they give the exact condition under which **a plain limit, with full freedom below it, is the best that can be done** [@amador2006, p. 3-4, authors' version].

Marina Halac and Pierre Yared asked the next question: what if nobody can *prevent* the breach, and can only punish later? Under a condition on the distribution of the shocks, the best rule is still a limit, with the largest possible penalty for whoever passes it. Two things change. The limit is **looser** than it would be with perfect enforcement. And, under very large shocks, breaching and paying is part of the plan. The authors compare this to a rule with an escape clause that is used in defined circumstances and is costly afterwards [@halac2022, p. 2093-2096].

The two papers are about savings and public accounts. The bridge to a bank is ours, and carries three pieces of advice.

- **A limit that is met is worth more than a limit that looks good.** If your organisation cannot make 12 hours hold, 24 that hold protect more.
- **The exception has to cost something to whoever uses it**, or the limit is decoration. By the theorem above, let the cost be useful.
- **Maximum punishment does not travel.** In the model, whoever breaches knows their own reason and answers for it. In a team, punishing the breach teaches people to hide it. That is the subject of [aula:mamensageiro].

## A limit for the house has to be divided, and the division surprises
Alameda's board says: "we accept at most a 5% chance of losing data in any system this year". The bank has 40 systems. What is the limit of each?

Many people answer 5%. If each system has 5%, with independence, the chance that *some* system fails is $1 - 0.95^{40} \approx 87\%$. The appetite of the house was broken by 40 obedient areas.

::: teorema Sharing out a limit
For the chance of at least one failure among $n$ independent and equal systems not to pass $P$, each one needs $p \le 1 - (1-P)^{1/n}$.
:::

::: demonstracao
None fails with chance $(1-p)^n$. The requirement is $1 - (1-p)^n \le P$, that is, $(1-p)^n \ge 1 - P$. Both sides are positive; take the $n$-th root, which keeps the order, and isolate $p$.
:::

With $P = 5\%$ and $n = 40$, this gives $p \le 0.13\%$, **almost forty times** smaller than the board's number. And an equal split is rarely the best. Protecting payroll costs one amount, and protecting the list of extensions costs another. Divide the total so that the next pound spent reduces the same amount of risk everywhere.

The FSB defines a limit in exactly this way: the allocation of the total appetite among areas, risks and concentrations [@fsb2013, p. 3]. And it warns that the limits of each area have to consider how risks interact [@fsb2013, p. 6]. A list of limits that nobody has added up is not the translation of the appetite. It is a collection of numbers.

## When it is the limit that is wrong
Protecting the limit from one case in a hurry is not the same as treating it as sacred. Limits are born from guesses, they age and sometimes they were wrong from day one. The trouble at Alameda was the **timing** and the **motive** of the proposal, and not its existence. Five questions separate an honest review from an escape.

1. Was the proposal born when *nobody* was outside the limit, or did it arrive together with an expiry?
2. Is there new data about the harm? A recovery test showing that 30 hours can be rebuilt in an afternoon is data. "It is hard to comply" is data about the cost, and counts too, but answers another question.
3. Does whoever proposes it gain from the new limit? They may propose. Someone else decides.
4. What changes for the systems that comply today? That was Noa's question, and it brought down the 72-hour idea.
5. Can the limit *tighten* by the same route? If reviews only loosen, they are not reviews.

The fifth is a test you can run on the archive. List the last ten limit changes in the house. If all ten went up, the conclusion does not depend on any one of them.

## Each field of the exception prevents a sentence
| Field | The sentence it prevents |
|---|---|
| Rule and limit affected | "I thought something else had been cleared" |
| Case, with a name and a boundary | "If payroll can, accounts can too" |
| Reason and cost of meeting the rule today | "It has always been like this" |
| Who may be affected, and whether they were told | "Nobody complained" |
| Provisional condition, with who carries it out | "I thought someone was making the copy by hand" |
| Cap: up to how much, besides until when | "But the date has not come yet" |
| End date and what happens on it by itself | "It was left blank, so it is valid" |
| What is left before it can end, with a date for each step | "We are looking into it" |
| Count from the **first** request | "This is a new request" |
| Who asked, who approved, who answers | "Everyone knew" |

The line before last is the least used and the cheapest. Keep the date of the first day outside the limit, and not that of the latest sheet.

The field "what happens on it by itself" deserves a decision. There are three designs. In the first, the authorisation ends and the dashboard goes red. In the second, the system is blocked. In the third, the subject goes up a level. The second looks firm and can be cruel: blocking payroll on 30 April punishes those waiting for their wages. Choose by the damage that the block itself would do.

# quebre
## Challenger: six waivers in a row
The accident of the space shuttle Challenger, on 28 January 1986, appears in other lessons because of the meeting the night before, in [aula:quemdecide]. What matters here is a less famous mechanism, which ran during the six months before. It is the story of an exception.

In mid-1985, a flight came back with signs that a primary seal ring had failed in one of the rocket nozzles. The manager of the rocket project, at NASA's Marshall centre, imposed a **launch constraint**. The name is strong, and so was the internal definition: until the problem was solved, or there was enough reason to believe it would not occur, it counted as a bar to flying [@rogers1986c6, p. 137].

After that, the same manager **waived** the constraint on each following flight. The person who set the limit was the person who lifted it [@rogers1986c6, p. 137-138]. The levels of command above him did not know about the constraint, or its reason, or the six consecutive waivers [@rogers1986c5, p. 84]. The internal rule required that they know [@rogers1986c6, p. 139].

The last flight brings one more detail. The company that made the rockets had asked for the problem to be closed, and the tracking system marked it as closed, by mistake. So the waiver for that flight did not leave even a signature [@rogers1986c6, p. 144]. The commission concluded that those responsible accepted a growing risk because, last time, they had got away with it [@rogers1986c6, p. 148]. It also wrote that nothing in the system *required* the waivers to pass through every level [@rogers1986c5, p. 104].

Run this lesson's ruler over it. There was a limit, an owner and a record. Four things were missing: another person to authorise, a count that added up the waivers, a condition that reduced the harm and a date for the repair. One request per flight looked like rigour. It was an automatic renewal with six signatures.

## Silicon Valley Bank: the ruler changed, and the risk stayed
In the Alameda meeting, someone proposed raising the limit to 72 hours. Silicon Valley Bank, in California, did a refined version of that. The bank failed in March 2023, and the Federal Reserve, which supervised it, published in April a harsh examination of the bank **and of itself**.

The bank measured how much its long-term value would fall if interest rates rose. That internal limit was breached, on and off, from 2017 [@fed2023, p. 3]. In April 2022, instead of reducing the risk, management changed an assumption in the model: it began to assume that deposits would stay in the bank for longer. The measure improved. Nothing had left the balance sheet, the report writes, and the assumption had little support [@fed2023, p. 63].

The relief was brief. Rates went on rising, and the limit was breached again [@fed2023, p. 63]. The report also points to two gaps that are directly the subject of this lesson. The appetite statement approved by the board carried only the short-term profit measure, and the measure that had been breached **was not part of it**. And the policy did not say what to report when a breach dragged on [@fed2023, p. 62].

The difference between the two manoeuvres deserves attention. Raising the limit leaves a trail: everyone sees that 24 became 72. Changing the assumption keeps the 24 on the wall and swaps the clock. So the rule for exceptions has to cover **the way of measuring** too: a change of method in a measure that is outside its limit counts as a request for an exception, and the dashboard shows both numbers for a while, the old and the new.

## JPMorgan: the temporary exception that was waiting for a new ruler
In January 2012, a derivatives portfolio at the bank JPMorgan pushed the possible one-day loss past the limit of the whole bank. The United States Senate's investigation kept the papers, and they show an exception that, in form, looks exemplary.

It had a number: from 125 to 140 million dollars. It had a date: 31 January. It had authority: it was approved at the top, in writing. And it had an explanation: a new model, about to be approved, would lower the measure [@psi2013, p. 365]. The model was approved on 30 January and applied to the figures for the 27th. The possible loss of that area fell from 132 to 66 million, with the same portfolio [@psi2013, p. 25, 368].

Between 1 January and 30 April, the limits and warnings of that area were passed more than 330 times. One of them was exceeded by more than 1,000% in April [@psi2013, p. 337]. The bank explained that the limits served as an alarm to start a conversation, and not as a barrier [@psi2013, p. 344]. The losses for the year came to 6.2 billion dollars [@psi2013, p. 8].

What was missing from the perfect exception? A **provisional condition that somebody checked**. The request did make a promise: it said that action had been taken to lower the measure, and would continue. In the days that followed, the traders **bought more**. On the 27th itself the area was already over its own temporary limit, of 105 million, and closing in on the limit of the bank [@psi2013, p. 365-367]. Those waiting for the new thermometer did not look at the medicine. The person who approved it said that they tended to decide that kind of request in seconds, trusting the team [@psi2013, p. 365]. One field on the form would have changed the conversation: *what gets smaller by the 31st, and who checks on Wednesday?*

## Emergency contracts: the term was there, and the exception went on
The three cases above are foreign and large. Brazil has one that lives in every town hall, and that became law, abuse, new law and a ruling of the Supreme Court.

The general rule is that government buys through public tender. There is an exception for emergencies: contracting directly, with no competition. The old law, from 1993, had what this lesson asks for. There was a defined reason, a maximum term of 180 days and a ban on extension. And even so the exception became endless.

How? The Supreme Court explains in the summary of its 2024 ruling. The law banned **extending the contract**, and said nothing about **contracting the same company again**. The result was a line of emergency contracts one after another, all new, all within the term [@adi6890]. It is billing's reopened request, on a national scale. The law watched the paper, and what needed watching was the case.

The 2021 law made the repair. The term rose to one year, **counted from the date of the emergency**, and hiring the company again on the basis of the same waiver was banned [@lei14133, art. 75, VIII]. The Supreme Court upheld the ban and adjusted its scope: it applies to the same emergency when the total passes one year, and does not stop the company from competing in the tender that comes later [@adi6890].

The law brings two more good ideas. Whoever uses the exception to keep a service running has to take the steps towards the tender that will replace it. And the responsibility of whoever **gave rise** to the emergency must be examined [@lei14133, art. 75, § 6]. The case law of Brazil's federal audit court has a name for that last case, "manufactured emergency", which Arquimedes Rodrigues adopted in a dissertation at the Federal University of Paraíba when he studied emergency purchases of medicines by the Ministry of Health between 2015 and 2020 [@rodrigues2020, p. 8]. It is the deadline that everyone saw coming and nobody dealt with.

This leaves three repairs for any rule about exceptions: count from the event, and not from the paper; ban the restart, and not only the extension; and ask where the urgency came from.

## Forty-two notices in a year: when renewal costs one signature
One case is missing, in which the end date exists, is written in law and works exactly as drafted. The American law on national emergencies says that an emergency declared by the president **ends on its own** on its anniversary, unless he publishes a notice of continuation in the 90 days before. It also says that, every six months, both houses of Congress shall meet to consider a vote on ending it [@usc1622, subsections *b* and *d*]. It is the expiry clause that this lesson recommends, with a review in the middle.

We searched for the notices in the American official gazette. Between 28 December 2025 and 28 December 2026, 42 were published. The oldest of the set continues for one more year an emergency declared on 14 November 1979 [@fr2026]. The longest-lived exception on that list is 47 years old, in instalments of one. The count is ours, made from the titles of the notices, and does not judge whether each emergency is justified.

Why did the date not hold? Go back to Gersen: the term changes *who has to move*. But moving, here, means publishing one page. The default rule favours the end, and the cost of beating it is close to zero. **What protects you is the date multiplied by the useful effort of renewing.** With zero effort, the product is zero. It is the same result as the model in "Line by line", seen from the other side: there, effort that only tires destroys value; here, the absence of any proof turns renewal into a calendar entry.

Research on laws with a term is less encouraging than the speeches about them. Tanner Jones and Ryan Quandt sum up what existed before their work: studies had yet to find a gain in efficiency, and the agencies subject to a term seemed to be renewed by the same inertia that the term was meant to overcome. Their own study, of American states, estimates an enormous effect, of 59.8% on output per person [@jones2025]. Be suspicious. A clause that raised output by more than half would be the greatest discovery in economics. With a second method, the authors themselves see a robust result in one state only, Tennessee, and of 3,000 dollars per person. We read the abstract. The lesson for your organisation is modest: **a date is necessary for a review, and does not guarantee that anyone reviews**.

::: limite What three disasters do not prove
Challenger, Silicon Valley Bank and JPMorgan were chosen because they went wrong. Nearly every bank and nearly every building site has renewed exceptions that never made the news, and nobody wrote a report on those. The cases show **how** the failure happens. They do not say how often. They were also told by people who already knew the ending, and then every signal looks plain. And the Senate report is a document of political accusation as much as of inquiry: the bank disputed part of its readings.
:::

## So does a written appetite improve the result?
There are three kinds of evidence, and they do not say the same thing.

**Correlation in American banks.** Andrew Ellul and Vijay Yerramilli built an index of the strength and independence of risk management. Banks with a higher index before the crisis had a lower risk of extreme losses and better results during it. From 1995 to 2010, the previous year's index also goes along with lower risk and higher returns [@ellul2013]. The index measures the strength of the function, and not the existence of a statement. Walter Gontarek and Yacine Belghitar looked at appetite itself and report an association between appetite practices on the board, performance and extreme risk [@gontarek2018]. We read only the abstracts of both.

**Inspection.** From 2024 to 2026 the European Central Bank compared the appetite frameworks of 47 banks in 14 countries. On paper, things go well: all update the framework every year, and all have limits and an escalation process. In use, less so. About half do not cover every risk that they themselves consider material. Common weaknesses include frequent unplanned changes of limit, without adequate reason or approval. In almost half the cases, the control functions do not use the framework, or use it only in part, to challenge decisions [@ecb2026].

**A study from inside, in Brazil.** Carlos Vilela, at the Catholic University of Brasília, consulted the risk area of a large Brazilian bank to build an appetite framework. He sent 182 questionnaires, had 50 valid answers and discussed the result with five specialists of the house [@vilela2018, p. 41, 44]. The elements from the literature were considered relevant. It is the opinion of people who work with risk, in one bank, about what matters. The study does not measure whether the framework changed any decision. Marcus Georg, at the University of Brasília, took another path: he tried to **measure** the cyber appetite of a superior court from the weights that managers gave to criteria and from the controls already in place [@georg2023]. The idea is good: the appetite that counts is the one that choices reveal, and it can disagree with what the statement says.

An honest reading has three parts. There is an association between strong risk management and better results. The direction is uncertain: well-run banks may have good profits **and** good statements, without one causing the other. And the weak link, where someone went to look, is in the use, and not in the text.

## Three charges against appetite, and what to do with each
Marshall and colleagues organise the criticism with a scheme from the economist Albert Hirschman, made to examine social reforms [@marshall2019, p. 9, 19-21].

**Futility: it changes nothing.** The known risk is always only part of the total. The statement measures what fits on the ruler and is blind to the rest. *Defence:* write in the statement itself what it does not cover, with a name beside each item.

**Perversity: it worsens what it wanted to solve.** A limit seen as unrealistic or incompetent can push risk to where nobody measures. If Alameda's ruler is the age of the backup, someone can generate an empty file every six hours. *Defence:* test the thing, and not the sign. A backup only counts if it was restored, as in [aula:backuprestaura].

**Jeopardy: it spoils something else that is good.** A bad tool discredits the good ones. If the committee spends the morning on colours and averages, there is no time left for scenarios. *Defence:* count the decisions that changed because of the statement in the last year. If there were none, it is an expense.

The authors do not want to abolish the term: they conclude that it has value and needs to mature. The article is theoretical, with no data of its own. It also carries a hypothesis about the personality traits of risk seekers, which this lesson leaves out: explaining a breached limit by somebody's character tends to end the investigation too soon.

## Who signs and who suffers
In payroll there are three groups. Rute answers for it. The director approves. And hundreds of people, who are not in the meeting, may go without wages if everything goes wrong. The exception was *accepted*, but by whom?

An organisation's appetite is, almost always, the readiness of some to put others at risk. That does not make the exception wrong. It changes the question. Besides "does it fit our appetite?", you have to ask: **would those who may be affected know that this is happening, and would they find it reasonable?** When the answer is "they would not know", the form gains a field: how we will tell them, or why we will not.

There is also a use of the word exception that does harm. A person who uses a wheelchair and needs a different entrance is not *outside the limit*. It is the rule about the entrance that was written without thinking of them. Asking them to renew the "exception" every ninety days is an administered humiliation. The sign is this: **if the reason is not going to end, an exception is the wrong place for it.** Change the rule, for them and for whoever comes next.

## When the exception is the right answer
After so many bad cases, the opposite needs saying. A house with zero exceptions is rarely a safe house. Either the limits are so loose that they do not limit, or people have learned not to tell.

A well-used exception is a **sensor**. Three requests against the same rule in six months say that the work has changed and the rule has not. The first pass brings this up in its last question. Go one step further: take to the review of the rule the full list of requests, *including those refused and those that people gave up on making*. The second half only appears if someone asks.

# agora
## A request you can approve or refuse in five minutes
This is Alameda's payroll request, filled in. The data is invented. Copy the fields, not the numbers.

| Field | Text |
|---|---|
| Rule affected | Backup up to 24 hours old |
| Case | Payroll system. No other |
| First day outside | 8 March 2027 |
| Why we do not comply today | The supplier only delivers the daily backup on 30 April. Changing supplier takes six months |
| If it goes wrong | Up to 30 hours of entries to redo by hand. 1,900 people may be paid late |
| Who was told | Trade union and staff services, on 10 March |
| What reduces the harm | A manual copy on every pay night, made by two people and restored the next morning |
| Cap | If the backup passes 36 hours, the authorisation falls the same day |
| End | 30 April 2027. Without action, the item goes back to "act today" and goes to the committee |
| Steps until then | Contract signed on 20 March; test on 7 April; switch on 24 April |
| Renewal | One at most, of up to 51 days, requested before the end and with proof of the steps taken |
| Asked, approved, answers | Payroll team; director of operations; Rute |

Whoever approves reads three lines first: what reduces the harm, the cap and the steps. If one of them is empty, return it the same day. Returning it fast is a kindness.

## Exercises, from recognition to proof

::: exercicio 1. What is this called?
Say whether it is a breach, an exception, a planned margin, a change of rule, a permanent acceptance or a legal obligation not met. (a) "The shared password stays until the audit is over." (b) "The site may be down 40 minutes a month, and has been down 25." (c) "From now on, small projects need no review." (d) "The laboratory may use the old freezer until 12 June, with hourly readings, under Ivo's responsibility." (e) "We keep former clients' data beyond the legal term, with the board's approval." (f) "The gate broke yesterday, and nobody saw it."
:::

::: solucao
(a) A breach with an excuse. It has no owner or date, and the event it names is the audit, and not the repair.

(b) A planned margin. There are 15 minutes left.

(c) A change of rule. It may be good, but it goes to whoever approves rules, and "small" needs a measure.

(d) An exception. The cap is missing: at what temperature does the authorisation fall?

(e) A legal obligation not met. The board's approval does not settle it. Call the legal team.

(f) A breach. The first action is to repair it, and the second is to find out why nobody saw.
:::

::: exercicio 2. The queue that does not empty
A house approves six exceptions a month, of 30 days. At 70% of expiries there is a renewal. How many are open, on average? What if only one renewal is allowed? What if the house prefers to cut approvals by half, without touching renewals?
:::

::: solucao
Mean life: $30/(1-0.7) = 100$ days. Open: $6 \times 100/30 = 20$.

With one renewal: $30 \times 1.7 = 51$ days, and $6 \times 51/30 \approx 10$.

Cutting the inflow by half: $3 \times 100/30 = 10$.

The two measures reach the same stock. The difference is in who pays. Cutting the inflow refuses new cases, including good ones. Limiting renewals reaches the old ones, which have already had their chance. There is an effect the sum does not show: if the cap on renewals pushes people to open "new requests" for the same case, the inflow rises and the gain vanishes. That is why the count starts at the first request.
:::

::: exercicio 3. Places for risk
The board accepts a 3% chance of serious harm per month, in total. Each exception brings 1% a month, and today there are six. (a) What is the chance in the month? And in three months? (b) How many fit? (c) Four of the six depend on the same old server. What changes?
:::

::: solucao
(a) $1 - 0.99^6 \approx 5.9\%$ in the month and $1 - 0.99^{18} \approx 16.5\%$ in three.

(b) $0.99^n \ge 0.97$ gives $n \le 3.03$. Three fit.

(c) If the server is the main cause for the four, they behave almost as one. The chance of some harm falls to about $1 - 0.99^3 \approx 3\%$, and it looks as if it fitted. But a single event now brings down four systems. The chance was respected and the size was not. The board's limit was incomplete: it needed to say also how many may fall on the same day. The cheapest action is to replace the server, which closes four exceptions at once.
:::

::: exercicio 4. When to light the amber
A system's disk fills by 1.5 percentage points a day. The house limit is 90%. Buying and installing space takes 12 days. The measure swings by 3 points. Where does the warning go? The manager finds the number too low and proposes 80%. What do you answer?
:::

::: solucao
$A = 90 - 1.5 \times 12 - 3 = 69\%$.

At 80%, there are less than seven days to the limit, and the purchase takes 12. The warning would ring five days late. There are two honest ways to reach 80%: shorten the purchase to four days, with space contracted in advance ($90 - 6 - 3 = 81$), or reduce the growth. Changing the warning alone gives comfort and does not give time.
:::

::: exercicio 5. Bureaucracy under another distribution
In the model of "Line by line", suppose the benefit follows an exponential distribution with mean $m$, with $h \ge k$. (a) Show that $W(c)$ has the sign of $m - k$. (b) Conclude what the ideal effort is. (c) Now suppose a long tail, of the Pareto kind: $1 - F(b) = (b_0/b)^{\alpha}$, with $\alpha > 1$. Show that the best cut is $b^* = \alpha k$, when that value falls above $h - k$. (d) Translate it for a director.
:::

::: solucao
(a) With density $f(b) = \frac{1}{m} e^{-b/m}$, we have $\int_{b^*}^{\infty} (b - h - c) f(b)\,db = e^{-b^*/m}\,(b^* + m - h - c)$. As $b^* = h - k + c$, what is left is $W(c) = e^{-b^*/m}\,(m - k)$. The exponential is positive, so the sign is that of $m - k$.

(b) If $m > k$, $W$ is positive and shrinks as $c$ grows: the ideal is $c = 0$. If $m < k$, $W$ is negative and rises towards zero: the ideal is to ban. The harm $h$ does not decide *whether* it pays to make asking harder, although it changes the size of the result.

(c) For the Pareto, $\dfrac{f(b)}{1-F(b)} = \dfrac{\alpha}{b}$. The condition of the theorem becomes $k\alpha/b^* > 1$, that is, $b^* < \alpha k$. While the cut is below $\alpha k$, making it harder helps; above, it hinders. The maximum is at $b^* = \alpha k$. With $h = 60$, $k = 20$ and $\alpha = 2.5$, the cut is 50, and the ideal effort is $c = 10$. Here the middle beats the ends.

(d) "If nearly every request is worth about the same, a long form only uses up people: allow or ban. If most are worth little and a few are worth a great deal, a moderate filter pays. In any case, a filter that informs the decision is better than one that tires." Marking criterion: the answer has to say that the result depends on the **shape** of the distribution, and not on a preference about bureaucracy.
:::

## A qualifying case: the buses of Vale Sereno
Vale Sereno is a fictional bus company, and the numbers are invented. It has 120 vehicles. The house rule asks for a brake service every 10,000 kilometres, with a limit of 11,000. The workshop has been under building works since October. Today, 1 July, 14 buses run under an exception up to 12,500 kilometres. The exception was approved in October, renewed in January and expires today. The director of operations asks for the third round and proposes, while at it, raising the house limit to 13,000.

The documents on the table:

1. The director: "nine months, no accident caused by brakes".
2. The manufacturer: on flat routes, it accepts 15,000. It says nothing about hills.
3. The workshop: in the latest inspections, 4 of the 14 buses under exception had pads below the replacement mark. Among the other 106, there were 3.
4. The system: 5 of the 14 appear with "first request in April". The head of the workshop says they are the same ones from October, reopened.
5. The drivers: they were not told. They found out from a note in the workshop.
6. The planning team: stopping the 14 today cuts for three weeks a route that carries 6,000 people a day, including to the hospital.
7. An outside workshop can service five a week, at a high cost.

**Question.** Write the decision, in up to two pages, for the board. Say what you do today, what you do in 30 days, what you do not know and what would change your position.

::: solucao
There is more than one defensible answer. All of them have to pass through these points.

**The numbers, read with care.** It is 4 in 14, or 29%, against 3 in 106, or 2.8%. The difference is too large to be chance: Fisher's exact test gives $p \approx 0.003$. It does not prove that the extra distance is the cause, because the 14 may be the oldest or the ones on the hills. For today's decision it makes no difference: on *these* vehicles the brakes are worse.

**Nine months without an accident.** By the sum in "Predict", that fits a chance of up to 28% a month. The director's argument is true and almost empty.

**The manufacturer.** It applies to flat routes. If any of the routes has hills, the document does not cover it. Ask before you use it.

**The reset clock.** The five April requests are from October. It is the third round for all of them.

**Answer A, withdrawal in order.** The 4 with pads below the mark stop today. There is no exception for a defect already found. The other 10 are inspected within 48 hours and go to the outside workshop, five a week. Until then they run on flat routes only, with a daily visual inspection and drivers told, with a right to refuse. End on 15 July, with no renewal.

**Answer B, stop the 14.** Defensible if the inspection within 48 hours is not possible or if every route has hills. It needs a plan for the hospital: a hired bus, a shortened route, a notice to the city. Whoever chooses B without mentioning the 6,000 people has swapped a visible risk for one they chose not to see.

**The 13,000 limit.** Refuse it *today*, in both answers. The proposal was born from one case and arrived on the date of the expiry. It can return in 90 days with wear data by type of route. The right answer may turn out to be 15,000 on the flat and 8,000 on hills.

**Marking criteria, out of 10 points.** Separate the 4 from the 10 (2). Notice the reset clock (1). Read "nine months" with the sum (1). Put the limit on the manufacturer's document (1). Treat passengers and drivers as the ones who run the risk (2). Refuse the change of rule by this route, with a way to reopen it (1). Date, cap and person responsible (1). Say what you do not know and what would change the decision (1). Whoever renews the 14 as they are, on any justification, loses 3 points. And remember: in a real case, there are traffic and labour rules to meet, and a qualified person has to sign.
:::

## A research project that fits in one semester
**Question.** In an organisation, what predicts that an exception will be renewed: its risk, the area that asks or the number of earlier renewals?

**Data.** Two or three years of the exceptions register, with no names of people: date of the first request, expiries, renewals, reason, area, provisional condition and end. Expect 80 to 300 cases in a large house.

**Method.** Survival analysis, which also makes use of those still open. A curve of permanence by group and a proportional hazards model with the three explanations. Then ten conversations with people who asked, to learn what the register does not tell.

**Threats to validity.** Requests reopened as new ones shorten the measured life: join those about the same case before you start. Exceptions that were never recorded do not appear, and are probably the worst. One house does not represent the others. And the renewal may have been right: the study measures duration, not error.

**Care.** Agree beforehand that no result will be used to appraise people. Without that, the register improves and the truth gets worse.

# lembrar
## What is still debated
**Is the word appetite worth having?** Aven defends the concept when suitably interpreted [@aven2013]. Power sees a poor version of it at the centre of a failure [@power2009]. Marshall and colleagues stand in the middle: useful as a provocation, dangerous as a measure [@marshall2019, p. 19-22]. The three agree on something that practice forgets: the number alone is not the appetite.

**Is a limit a barrier or an alarm?** JPMorgan told the Senate that its limits were alarms [@psi2013, p. 344]. Aviation treats its own as a barrier. Both exist, and the fault lies in not saying which is which. Write next to each number: *past this, stop* or *past this, we talk within so many hours*.

**A short term or a long one?** A short term forces people to look. It also fills the diary with renewals and teaches them to rubber-stamp. Hamilton bet on the first effect, and Gersen warns that the second is possible [@gersen2007, p. 251-252]. The American emergencies side with Gersen. We did not find a study that measures this with risk exceptions in companies.

## Questions without a firm answer
**What makes an appetite statement change decisions?** The European Central Bank observed, in 2026, that in almost half the banks in the sample the control functions do not use it, or use it in part, to challenge decisions [@ecb2026]. The report does not explain why. A possible study: choose credit or product decisions that were refused, in banks with and without that use, and follow through the minutes what was cited. *Data:* minutes, in confidence. *Threat:* the minutes record the presentable reason, and not always the one that weighed.

**How long does an exception live?** The numbers we found come from comments in code [@liu2021]. The project in the previous section is a start. What would change our conclusion: to find that most renewals happen for want of a part or a contract, and not out of habit. In that case, the lever would be procurement, and not a renewal rule.

**How do you add up exceptions of different kinds?** Data with no backup, a door with no alarm and an expired contract have no common unit. The aviation list warns that it does not add up for you [@anac91012, p. 33]. Using money as the unit allows a sum and erases whoever gets hurt. Working with no unit forces you to judge. This lesson has no solution, and distrusts anyone who offers a single score.

## For Monday
Set aside forty minutes and the list of exceptions. If there is no list, that is the first step.

1. Mark the ones with no date. They are breaches with a nice name. Return them today.
2. Write next to each one the date of the **first** request. Add up the days. Prepare for a fright.
3. Ask, one by one: what has got smaller since the approval? If the answer is "nothing", the provisional condition is missing.
4. Look for what would bring down three on the same day. Fix that before anything else.
5. Find the rule with the most requests. Take it to review, with the requests attached.
6. Choose an exception that your organisation **should** have given and refused. Ask why.

## When not to use this
Do not open an exception for a legal obligation, for a defect already found that can hurt someone, or for something that is not going to end. In the first case, call the legal team. In the second, stop. In the third, change the rule.

And do not write an appetite statement for a risk that nobody measures. Start with the measure. A team of five people does not need a committee either: the Wednesday sheet, with an owner and a date, already does the whole job.
