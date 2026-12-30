# ideia
## "Freeze" is one word for four decisions
In the first pass, the critical day turned into a window: a change also occupies the days on which someone watches the result. One question is left that Caio's sheet did not ask: **protect the day of what?** Companies use the same word, freeze, for different reasons, and each reason asks for a different rule.

Audris Mockus and colleagues, describing how Meta handles the subject, report that the practice is widely used and almost absent from the scientific literature [@mockus2025, p. 211:1]. Their text and that of another team at the same company make it possible to separate the reasons [@mockus2025, p. 211:12-13; @abreu2025].

| Reason | What is feared | Rule that matches | Common mistake |
|---|---|---|---|
| Many people using it | The same failure reaches more people | Hold back what touches the path most used that day | Holding back what nobody uses as well |
| Few people to fix it | The failure lasts longer, because the team is away | Hold back changes with no author on call | Thinking it applies only to the peak |
| A single event | That specific function has to work | Stop only that, for hours | Stopping the whole company |
| A version being stabilised | What is tested changes while it is tested | Stop adding novelties to the version | Using the rule on people who release every day |

On Black Friday, Meta gives the first two at the same time: fewer people available and far more use [@abreu2025]. On an ordinary weekend, only the second. A Brazilian bank on the fifth working day, which is payday, has the first in full and hardly any of the second, because the whole team is there. **If the reason is the second, it can be solved with an on-call rota, and not with a calendar.**

::: definicao Critical day, window and freeze, in this lesson
A **critical day** for a service is a day on which the same failure causes much more harm than on an ordinary day, because it reaches more people, lasts longer or leaves no second chance. The **window** of a change runs from the moment it goes in to the hour when the team stops watching it closely. The **freeze** is the rule that says changes do not go in when the window would touch a critical day, with three pieces of information: which services, which kinds of change and who may grant an exception.
:::

The definition is this lesson's own, and the word "service" does work in it. There is no such thing as a critical day for the bank. There is a critical day for payments, for payroll, for opening accounts. Opening accounts may not have any.

## Close, payday and peak ask for different protection
The aim of this lesson brings together three words, and they fail in different ways.

**The close** is sensitive to **consistency**. Few people look at the app at 11pm on the 31st, and even so it is a terrible time to change the interest calculation. The bank adds up the month with a single rule. If half the accounts were calculated before the change and half after, the total has no explanation. The harm does not show in failures per minute. It shows days later, in the reconciliation, and sometimes it means redoing the month. There are three clocks: the close of the day, of the month and of the year. A change that runs across midnight has already crossed the first.

**The payment** is sensitive to the **deadline**. The money has to arrive today. An hour's delay at 10am can be recovered by the evening. At 10pm on the last day, it cannot.

**The peak** is sensitive to **load**. What breaks is capacity, and everybody suffers, including those who received no salary at all.

The same day can be all three. The fifth working day is payday and peak. The last working day of the month is the close and, for many people, payday. Write on the sheet which of the three you are protecting, because the list of what stops changes: at the close, changes to calculations and to the structure of the data stop; on payday, those on the money's path; at the peak, those that use up capacity.

## The word comes from the days when a version travelled on tape
The practice is older than the internet. When a version came out every few years, recorded on a disc or inside a device, correcting it afterwards was extremely expensive or impossible. It made sense to stop touching it and only test. In Linux, the stabilisation period lasted 62 days on average, according to a survey that the Meta group cites. With services that release all the time, that meaning lost its object. The group observes that, at Meta, the freeze came to be set by the world's calendar, and not by the maturity of the version [@mockus2025, p. 211:3 and 211:18].

The change of meaning matters in a migration. In the old sense, freezing **improves** what was frozen, because the time is used for testing. In the new one, freezing only **postpones**. A change waiting in the queue does not get better on its own. Anyone who counts on the first effect and practises the second gets a surprise in January.

Brazil's electricity sector uses the new meaning without using the word. On the voting weekends of 2026, the system operator banned maintenance that carried a risk of cuts, from the early hours of Saturday to Monday morning, asked for teams on standby and ran with lower flows [@ons2026]. Notice that these are three measures. Not touching anything is only the first.

## Four similar names
- **A maintenance window** is the time when it **is allowed** to touch things, usually at night. A freeze is the opposite: the period when it is not. A service that never closes does not have the first and may still need the second.
- **A change calendar** is the list of everything that is going to change and when. It serves to find collisions. The calendar of critical days is the layer beneath, on which that list is drawn.
- **A project milestone** is a date someone promised. A critical day is a date nobody chose. When the two coincide, it is the milestone that should move.
- **A capacity pause** means no longer creating artificial load, such as mass copies and heavy reports. It often protects more than stopping changes, and it is hardly ever on the sheet.

## What stays in the neighbouring lessons
Deciding whether the numbers allow the wave to go up belongs to [aula:gateonda]: here, the wave is approved, and it is the day that will not do. The spare machine capacity for copying data without getting in the way is in [aula:capacidademig]. The way back, in [aula:corte]. The case of incidents that repeat, in [aula:itil]. The first hour of a crisis, in [aula:primeirahora]. The British regulator's numbers on large and small changes have already been told in [aula:bigbang]; here come those for emergency changes.

# imagine
## The flower shop closes; the bank does not
**Where it gets it right.** The day of the building work and the days of settling in are different things, and the customer meets the second. The peak is also known a year ahead. Deciding on the Thursday is a choice, and not bad luck.

**Where it misleads.** The flower shop can change its counter in a week in February, with the door shut. A bank with instant payments has no week in February. Every month brings back payroll, tax deadlines and the close. A shop's calendar has a few dates with space around them. A bank's is a fence with some gaps, and the next sections measure the gaps.

**What it hides.** The shop's owner decides alone and works at the counter on Sunday. In the bank, the people who choose the stopped days are not the ones who spend Christmas Eve on call, nor the ones whose fix was put off until January. The question "who waits?" needs to be on the sheet beside "what are we protecting?".

# preveja
## "At the peak, the harm is ten times greater": measure before you repeat it
Ask three people to guess how much traffic grows on the busiest day. The answer usually comes in multiples of five or ten. Pix, Brazil's instant payment system, has public numbers, and they are surprising.

In 2025, the central bank's system settled an average of 225 million operations on Fridays and 148 million on Sundays [@bcbspi2025, p. 14]. The strongest day of the week has **1.5 times** the weakest. Now by hour, in the same report: from 6pm to 7pm, 13.3 million go through; from 4am to 5am, 1.1 million [@bcbspi2025, p. 14]. The full hour has almost **13 times** the empty one.

An uncomfortable conclusion for people who make calendars: **to reduce the number of people affected, the hour counts far more than the day.** Going in at 5am on a Friday exposes fewer people than going in at 6pm on a Sunday.

The story has another side, and it rules out the tempting solution of doing everything at night. At 4am the team is sleepy, the supplier does not answer and the defect that appears only under load does not appear. It waits for the morning's traffic. Google's workbook gives the same warning: performance defects typically show only under heavy load, and releasing off-peak probably will not trigger them [@canario2018]. The usual way out is to go in at an hour of medium traffic, with people awake, and for a few: 1% at midday exposes fewer than 100% at 4am.

::: limite What the average does not tell
These are averages for the central system, which settles between institutions. The record for Pix as a whole is higher and uses another count: 331.3 million on 18 December 2026 [@agenciabrasil2026]. Do not divide one number by the other. And inside a bank with many salaries, the fifth working day may weigh far more than 1.5. Measure your own.
:::

## So why protect the day?
If volume grows so little, the calendar needs a better reason than "there are more people". There are three, and none of them is volume.

**The failure caused by the load itself.** Close to the limit, 20% more requests do not cause 20% more waiting; they cause a queue that never ends. The sum is in [aula:capacidademig] and in [aula:fila]. Haryadi Gunawi and colleagues gathered 597 public outages of 32 internet services, between 2009 and 2015. Of the 242 with a stated cause, 54 involved an upgrade and 31 involved load [@gunawi2016, p. 5-6]. These are causes that add up: a service weakened by the first falls with the second.

**The harm that does not wait.** Someone who is paid today in order to pay today misses the deadline. Arna Olafsson and Michaela Pagel, with data from a personal finance app, saw that spending rises when income arrives, at every level of income [@olafsson2018]. On payday, the failure meets the person at the moment they need the money.

**The confused cause.** If something breaks on an ordinary day, yesterday's change is the first suspect. At the peak there are two suspects, and the investigation doubles. The first pass showed this when it read change C.

## "If nothing changed, nothing breaks"
The most expensive hunch about freezes is that they guarantee a calm period. On 4 January 2021, the first working day of the year for many people, Slack went down. The team undid the day's changes, and they were not the cause. What had changed was the **use**. Over the holidays, traffic is the lowest of the year. On the first Monday, everyone comes back with empty local memory and asks for more data than usual. In the company's account, it goes from the quietest time of the year to one of its biggest days overnight. A piece of the supplier's network did not grow fast enough, and the monitoring dashboards depended on the same piece [@nolan2021].

The lesson for the calendar is a hard one: **the first day after the holiday is also a critical day, and nobody puts it on the list**, because no law creates it. The company decided to ask the supplier for extra capacity in advance at the end of the next holidays [@nolan2021].

## Four days of watching catch half
Caio said that the defect appears on the third day. How much appears by the fourth? Elijah Adejumo and colleagues followed 25,579 changes to Kubernetes, an open system used in the cloud. Counting from the day the change was merged, 50% to 58% of the problems were found in the first week, 72% within three weeks and about 88% within two months [@adejumo2026, p. 6].

An open project is not a bank, and a good share of those problems was found before reaching anyone outside. Even so, the order of magnitude takes apart the idea of a complete window. Four days catch the defects that shout. The ones that whisper, such as rounding and a fee charged short, get through any reasonable window. The next section shows why making the window longer does not solve it.

# rodar
## 2027 on paper: 37 critical days and few gaps
The meeting in the first pass had three dates. A retail bank has more. Let us mark the whole of 2027 with four short rules, valid for the payments service: the fifth working day; the 20th, or the working day before it; the last working day of the month, for the close; and Black Friday together with the first instalment of the 13th salary. Each critical day stops along with its eve, as in the three-level calendar.

The program counts on how many working days a change can **start** without its observation window touching a stopped day.

```python rodar
from datetime import date, timedelta

ONE = timedelta(days=1)
HOLIDAYS = {
    (1, 1),
    (3, 26),
    (4, 21),
    (5, 1),
    (9, 7),
    (10, 12),
    (11, 2),
    (11, 15),
    (11, 20),
    (12, 25),
}


def working(d, saturday=False):
    limit = 6 if saturday else 5
    holiday = (d.month, d.day) in HOLIDAYS
    return d.weekday() < limit and not holiday


def fifth(month):
    d = date(2027, month, 1)
    n = working(d, saturday=True)
    while n < 5:
        d += ONE
        n += working(d, saturday=True)
    return d


def back(d):
    while not working(d):
        d -= ONE
    return d


def critical():
    days = {date(2027, 11, 26), date(2027, 11, 30)}
    for month in range(1, 13):
        end = date(2027 + month // 12, month % 12 + 1, 1) - ONE
        twentieth = date(2027, month, 20)
        days |= {fifth(month), back(twentieth), back(end)}
    return days


def free(watch):
    stopped = critical() | {d - ONE for d in critical()}
    year = [date(2027, 1, 1) + ONE * i for i in range(365)]
    usual = [d for d in year if working(d)]
    good = [d for d in usual if not any(d + ONE * i in stopped for i in range(watch + 1))]
    return len(good), len(usual)


print("critical days in the year:", len(critical()))
for watch in (0, 2, 4, 7, 12):
    good, usual = free(watch)
    print(f"watch for {watch:>2} more days: {good:>3} of {usual} working days will do")
```

Read the middle column from top to bottom. With no watching at all, 187 days are left, three in every four. With the lesson's four days of watching, 94 are left, or 37%. With a week, 42. **With twelve days, none.** In 2027 there is no window of thirteen consecutive days that escapes all the dates.

```svg alt="Falling bars: 187 days with no observation, 135 with two days, 94 with four, 42 with seven and none with twelve, out of 254 working days" legenda="Each bar counts the days on which a change can start without its window touching a stopped day. In yellow, the four days used in the lesson."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Days that work for starting, 2027</text><path d="M34 60H388" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="388" y="54" font-size="15" text-anchor="end" fill="#a9b7c6">254 working days</text><rect x="48" y="104.8" width="46" height="125.2" rx="4" fill="#34d399"/><text x="71" y="97.8" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">187</text><text x="71" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><rect x="118" y="139.6" width="46" height="90.4" rx="4" fill="#34d399"/><text x="141" y="132.6" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">135</text><text x="141" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><rect x="188" y="167.1" width="46" height="62.9" rx="4" fill="#facc15"/><text x="211" y="160.1" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">94</text><text x="211" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><rect x="258" y="201.9" width="46" height="28.1" rx="4" fill="#34d399"/><text x="281" y="194.9" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">42</text><text x="281" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><rect x="328" y="228.0" width="46" height="2.0" rx="4" fill="#34d399"/><text x="351" y="221" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">0</text><text x="351" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">days of observation after the change</text></svg>
```

This result changes the conversation. The research cited above says that many defects take three weeks or more. The calendar says that there are no three weeks free. Both are true, and for that reason the calendar **cannot** be the main defence against the slow defect. What works against it is the daily check, in [aula:reconciliar], and a way back that stays open after the peak, in [aula:corte].

::: limite The program's calendar is simplified
I used the national holidays and Good Friday, and left out Carnival, Corpus Christi and city and state holidays. The fifth working day counts Saturday, by the rule explained in the next section. A real bank adds some dates and removes others. The shape of the curve, which plunges as the watching grows, survives those swaps.
:::

## Separating by service gives the days back
The alarming number came from a hidden choice: we treated "the bank" as one single service, with everybody's dates. I ran the same program with each service's own list. The division of the dates is this lesson's, to show the effect.

| Service protected | Dates in the year | Free with 4 days | Free with 12 days |
|---|---|---|---|
| Everything together | 37 | 37% | 0% |
| Salaries and 13th salary coming in | 14 | 76% | 50% |
| Taxes and payment slips | 12 | 80% | 54% |
| Month-end close | 12 | 79% | 54% |
| Card purchases | 3 | 96% | 92% |

No date lost its protection. Each one began to stop only what would fail on it. The card team, which was waiting on two days out of three because of tax day, hardly waits any more. And the twelve-day window, impossible for the whole bank, fits on half the year's days for payroll.

There is a condition, and it is one of architecture. **Separating the calendar is only worth it if the services fail separately.** If cards, payroll and taxes use the same database and the same program, a change to cards brings down payroll, and the top line of the table is the only honest one. The calendar reveals, in lost days, how much the mixture costs. It is an argument for the board that few proposals to separate systems manage to present: "this division gives us back a hundred days a year".

## Five rules facing the same peaks
How much does each rule protect? It depends on numbers that only your company has. The program below uses **invented** numbers to compare shapes of calendar, and what matters is the order among them, and not the value.

There are 90 days, with 3 changes ready per day. Each change has a 1.6% chance of bringing a defect, the average that the British regulator found for 2019. The defect appears on the same day in 40% of cases and is spread over the following twenty in the rest. On a peak day, it weighs six times as much. And there is one important assumption: when more than 3 changes go in on the same day, each one becomes 5% riskier for every extra change, because they get mixed up.

```python rodar
PEAKS = {26, 30, 36, 50}  # days of the period
DAYS = 90
ARRIVE = 3  # changes ready per day
CHANCE = 0.016  # defect per change
SHOWS = [0.40, 0.15, 0.10, 0.08, 0.07] + [0.0125] * 16
WEIGHT = 6  # a defect at the peak weighs 6


def harm(entries):
    total = 0
    for day, n in enumerate(entries):
        chance = CHANCE * (1 + 0.05 * max(0, n - ARRIVE))
        for delay, share in enumerate(SHOWS):
            weight = WEIGHT if day + delay in PEAKS else 1
            total += n * chance * share * weight
    return total


def schedule(is_open, per_day):
    queue, entries, wait = 0, [], 0
    for day in range(DAYS + 60):
        queue += ARRIVE if day < DAYS else 0
        n = min(queue, per_day) if is_open(day) else 0
        queue -= n
        wait += queue
        entries.append(n)
    return entries, wait / (ARRIVE * DAYS)


def touches(day, window):
    return any(day + i in PEAKS for i in range(window))


rules = {
    "no calendar": (lambda d: True, 6),
    "stop only on the day": (lambda d: d not in PEAKS, 6),
    "stop for the 5-day window": (lambda d: not touches(d, 5), 6),
    "stop 30 days, release all": (lambda d: not 22 <= d <= 51, 90),
    "stop 30 days, release 6 a day": (lambda d: not 22 <= d <= 51, 6),
}
for name, (is_open, per_day) in rules.items():
    entries, wait = schedule(is_open, per_day)
    print(f"{name:<31} harm {harm(entries):4.1f}   wait {wait:4.1f} days")
```

Four readings, from the least to the most surprising.

1. **Stopping only on the critical day hardly helps.** The harm falls from 5.3 to 5.0. The defects that fall on the peak came, in good part, from changes made on earlier days. It is the mistake on Caio's sheet, now with a number.
2. **Stopping for the window helps more, and costs waiting.** The harm goes to 4.8, with almost three days in the queue on average.
3. **Freezing for thirty days and releasing everything at once doubles the harm.** It rises to 10.7, because ninety changes go in together on the first open day.
4. **Freezing for thirty days and releasing gradually gives almost the same harm as the window**, with more than three times the wait.

The gain from the calendar in this sum is modest: 9%. It depends on the weight of the peak. I ran it again with other weights. If a defect at the peak weighs thirty times more, the window cuts the harm almost in half, from 9.9 to 5.6. If it weighs only double, **no** calendar improves anything, and the wait is pure loss. The question "is a freeze worth it?" has turned into another, which can be answered: how many times worse, for us, is a failure on the 20th?

## The sum for when postponing is worth it
The program has a formula behind it. It fits on one line and helps you to decide one change at a time.

::: teorema Postponing pays when the peak weighs more than the mixture and the wait
A change that is ready brings a defect with chance $p$, which causes harm 1 on an ordinary day and $H$ on a critical day. If it goes in now, a fraction $a$ of the defects would appear on the critical day. If it is postponed, none appears on the critical day, the chance of a defect becomes $p\,g$, with $g \ge 1$ because it goes in mixed with others, and the wait costs $p\,e$. Then postponing reduces the expected cost if, and only if,

$$ 1 + a\,(H-1) > g + e $$
:::

::: demonstracao
Going in now, the expected harm is $p\,[a H + (1-a)] = p\,[1 + a(H-1)]$. Postponing, it is $p\,g + p\,e$. Divide both by $p$, which is positive, and compare.
:::

Use the program's numbers, with $H=6$. A change that would go in **on** the critical day has $a = 0.40$ and a left-hand side of 3. Postponing pays even if the mixture doubles the risk. One that would go in four days earlier has $a = 0.07$ and a left-hand side of 1.35. If postponing makes it go in with a batch of ten others, the mixture may eat up the whole gain.

This is where the **three levels** of the first pass find their justification. The stopped level is for where $a$ is large. The "with care" level is for where $a$ is small and it is worth reducing only the chance and the time to go back. It is not a political compromise. It is the same sum with another $a$.

## What happens to the queue when the gate opens
A freeze does not make people stop working. The changes get finished and wait.

::: teorema The time to clear grows with how busy the team is
$\lambda$ changes become ready per day, and the team can release and watch up to $\mu > \lambda$ per day. After a freeze of $T$ days, the queue returns to zero only after $T\,\dfrac{\rho}{1-\rho}$ days, with $\rho = \lambda/\mu$. And if a fraction $f$ of the days of the year is frozen, the queue does not grow for ever only if $f < 1-\rho$.
:::

::: demonstracao
At the end of the freeze there are $\lambda T$ changes in the queue. From then on, $\lambda$ come in and $\mu$ go out each day, and the queue shrinks by $\mu-\lambda$ a day. The time to zero is $\lambda T/(\mu-\lambda)$. Divide the numerator and the denominator by $\mu$ to obtain $T\rho/(1-\rho)$. For the year, at most $\mu(1-f)$ go out per day on average, and $\lambda$ come in. The queue is bounded if $\mu(1-f) > \lambda$, that is, $f < 1-\rho$. The model treats the flows as continuous and regular; with variation, the real wait is longer.
:::

| How busy before the freeze | Days to clear after 30 days stopped |
|---|---|
| 50% | 30 |
| 75% | 90 |
| 90% | 270 |

A team that is 90% busy takes nine months to recover from one month stopped, and the next freeze arrives before that. The second half of the result is more serious still. If only 37% of working days will do for starting, the team has to be able to release, on each good day, almost three times what becomes ready per day. Otherwise the queue grows all year.

Medicine lived through this sum on a worldwide scale. In 2020 an international group estimated that twelve weeks of disruption by the pandemic would cancel 72% of adults' planned operations. If countries then worked 20% above normal, they would take a median of **45 weeks** to clear the queue [@covidsurg2020]. Our formula, with the same numbers, gives 43. The difference between stopping for twelve weeks and waiting for forty-five is the price of having little slack.

## The first open week, step by step
Banco Alameda, which is fictional, stopped changes to payments for ten working days in December. There are 30 changes ready, and the team can release and watch 5 a day properly. See the difference between opening the gate and opening the floodgate.

**The eve of reopening.** Denise does not ask "what is ready?". She asks, for each item in the queue: "do we still need this?". Six leave. Two turned into one. That leaves 23.

**First day.** Use is coming back, and the morning is treated as a critical day: nothing goes in before 2pm. Caio proposes starting with the largest, "to gain time". The sheet says the opposite. Three small ones that **reduce** risk go in, among them the repair of the alert that failed at the peak.

**Second day.** Five changes, two hours apart, each with its author present. At 4pm, an error. There is one suspect, and not twenty. Going back takes four minutes.

**Third to fifth day.** Another fifteen, at the same pace. One that touches the interest calculation is left until after the close.

**End of the week.** The queue is empty, with one change sent back. Denise writes down two numbers for the next calendar: how many changes the queue lost only because someone asked, and how many suspects there were when something broke.

# linhas
## Line 1: the Brazilian dates, one by one, with the source and the day it was read
"Critical days: 26 November, 30 November and 20 December." The first pass asked for someone to check the official source every year. I did that on 29 December 2026. The table gives what I found, and does not replace the legal department or the payroll one.

| What happens | Date | Where it comes from | What to watch |
|---|---|---|---|
| Monthly salary | By the fifth working day of the following month | Labour code (CLT), art. 459 [@clt459] | Saturday counts, as shown below |
| 13th salary, advance | Between February and November | Law 4,749, art. 2 [@lei4749] | The final deadline is the last day of November |
| 13th salary, remainder | By 20 December | Law 4,749, art. 1 [@lei4749] | In 2026 it fell on a Sunday |
| FGTS deposit, the workers' severance fund | By the 20th of each month | Law 8,036, art. 15 [@lei8036] | It coincides with other deadlines |
| Federal taxes | Several; many around the 20th and at the end of the month | Monthly schedule [@agenda2026] | It changes every month; check with the tax authority |
| Retirement and survivors' pensions | About ten working days, at the turn of the month | Annual calendar of the INSS, the social security institute [@inss2027] | Published in December of the previous year |
| Pix | Every day, 24 hours | Pix rules [@bcb1] | There is no closing time |
| Black Friday | Fourth Friday in November, as a rule | Commerce, no law | It spreads over the whole week |

**The question about Saturday has an answer.** The exercise in the first pass ended with 6 or 7 December 2027, depending on whether Saturday counted. The instruction that guides labour inspectors says that, in counting the days, **Saturday is included** and Sundays and holidays are left out, municipal ones too. It also says that, if payment is made through a bank, the money has to be available to the person by the fifth working day [@in2mtp, art. 14]. For December 2027, that gives Monday the 6th. A collective agreement may bring it forward, and the payroll department is the one to confirm.

The rule sets a trap that the program in the previous section revealed. In June and November 2027, the fifth working day falls on a **Saturday**. Anyone who pays by crediting an account tends to bring it forward to the Friday. The peak moves backwards, and a calendar made only from the letter of the law protects the wrong day.

**December 2026 showed the peak moving backwards.** The fifth working day, counting Saturday, was Saturday the 5th. An accounting schedule already listed salaries on the 4th [@agenda2026], and it was on Friday the 4th that Pix broke its record, with 330.5 million transactions. The deadline for the 13th salary was Sunday the 20th. The next record came on Friday the 18th: 331.3 million transactions and 220.7 billion reais [@agenciabrasil2026]. In both cases, the legal date stayed empty and the working day before it filled up. It is a strong calendar coincidence, and not proof of cause: they were also Fridays in December, with the shops full.

**The dates pile up.** In the schedule for December 2026, the 18th brought together the second instalment of the 13th salary, the FGTS, the contribution on the 13th salary, the payment slip for domestic employers and other obligations, ten in all [@agenda2026]. Each department knows its own. Only someone who puts the lists together sees the whole day.

**The municipal holiday is the classic gap.** The count changes from city to city. A national bank has a fifth working day on more than one date in the same month. For the central system, it is worth protecting the earliest and the latest.

## Line 2: how long to watch, without copying the four days
"The team watches the result for 4 more calendar days." That number belonged to the case. To find your own, use your own history, in half an hour:

1. List the last twenty defects caused by a change. For each one, write down the day the change went in and the day someone noticed.
2. Put the differences in order. See on which day 50%, 80% and 95% fall.
3. Watch closely up to the 80%. For the others, write down **which event** reveals them: the close, the bill, the annual statement.
4. Mark those events as checking dates, and not as stopped days.

Step 4 separates two things that the calendar tends to mix. Protecting the 30th because there are many people is one rule. Looking carefully on the 30th because that is when errors in balances appear is another. The change that went in on the 12th should be **live** on the 30th, so that the close tests it, with someone watching.

## Lines 3, 4 and 5: the request has to say which service it is about
The three requests on the sheet have a date and no content. What does request A change? If it is the account opening screen, Black Friday may not matter. If it is the card limit, it matters a great deal. A calendar by **service and kind of change** frees days without raising the risk.

| | Touches payment, balance or access | Touches another customer service | Internal use only |
|---|---|---|---|
| Large change, or no rehearsed way back | Stops for the whole window | Stops on the day and its eve | Goes ahead, with notice |
| Small, can go back in minutes | Stops on the day and its eve | Goes ahead, for a few first | Goes ahead |
| Fix for an incident or for security | Emergency route | Emergency route | Goes ahead |

Meta travelled this road in three stages, and the account gives numbers. First, a total block, contested by those who only changed internal tools. Then, lists of dangerous folders, chosen by experts. Finally, a risk score calculated for each change [@mockus2025, p. 211:13-14]. In an analysis of the past, holding back the same fraction of the changes, **27%**, the experts' list would have caught 38% of those that caused an outage, and the calculated score, 61% [@mockus2025, p. 211:14-15]. In the pause at the end of 2023, the company held back 16% of changes. 42% more changes went in than the year before, and outages fell by 52% [@mockus2025, p. 211:17].

The "Break it on purpose" section says why you should not believe in that 52% as an effect of the score. The direction, though, is of interest to any bank: **stop fewer things, and choose better which ones.**

And can a bank choose? Eileen Kapel and colleagues examined 175 thousand changes over a year at ING, 2.4% of which caused an incident. The risk score used in the company came from rules filled in by hand, and at separating good changes from bad ones it was almost level with chance: 0.55 on a scale in which 0.5 is heads or tails and 1 is perfect. The best of the statistical models on that measure reached 0.71 [@kapel2026, p. 4 and 6-7]. Read the two pieces of news together. The form on which someone ticks "low risk" is worth little. The model is better and is still often wrong. Before releasing by risk, check whether **your** classification has ever got anything right: take the last fifty incidents and see what risk the form gave.

## In what state the migration crosses the peak
An ordinary project can be put away during the critical day. A migration cannot: it is already live, with some of the accounts on the new system. "Stopping" means choosing in which position to stay. There are three options, and the discussion tends to jump straight to the first.

**Stay where you are.** Keep the current percentage. The peak becomes a test of the new system with real load and known exposure. It requires that this position should have spent a few ordinary days under observation, and that the way back should be rehearsed for the volume of the peak, and not for that of a Tuesday.

**Step back one rung beforehand.** From 50% to 25%, two days earlier. It looks prudent, and it is a **change**, in the worst week. It is only worth it if stepping back is routine, done several times, and if the old system can take the load again. An old system that lost machines after the wave cannot.

**Go forward to get away from the old one.** Sometimes the old system is the one that cannot take the peak. Then the risk lies in staying. The decision has to be taken weeks ahead, because the window of the wave counts too.

In any of the three, the critical day gives a measurement that no other day gives. Agree beforehand what will be written down: the longest queue, the part that came closest to its limit, what customer service heard. Those notes go into the criterion for the next wave, in [aula:gateonda].

## What you do extra, and not only what you stop doing
The electricity operator did not limit itself to banning maintenance: it put people on standby and reduced the flows. For a banking service, the list for the eve fits on six lines. It is this lesson's suggestion.

1. **Capacity requested beforehand, and not automatic.** The Slack case shows that a part that "grows by itself" may not grow in time. Ask for the increase with a date, from the supplier too.
2. **Automatic reduction switched off.** The same team saw servers being withdrawn in the middle of the crisis, because waiting looked like idleness [@nolan2021].
3. **A pause on loads that can wait:** the migration's copy, reports, reprocessing.
4. **A dashboard that does not depend on what it watches.** Open it from a home connection, on the eve, and confirm.
5. **People with names and shifts**, customer service included, and the sentence for customers ready.
6. **The way back rehearsed this week**, with the version that is live.

## Is going back a version a change?
The question comes up at 8pm on the critical day, and the sheet has to have answered it. My suggestion: **going back to what was live yesterday is always allowed, without prior approval, with notice.** Any other answer makes the person on call hesitate with the service broken, waiting for a signature.

The rule has one condition: the way back has to involve the program only. If the change altered the shape of the data, or if the new system has already written things that the old one does not understand, "going back" is a new operation, with a risk of its own. Then it follows the emergency route. The difference is in [aula:expandir] and in [aula:corte], and should be written on each change **before** it goes in: "plain way back" or "way back with data".

There is also the change that nobody calls a change. Switching on an option, altering a limit, loading a table of fees, changing a system password, renewing a certificate. If it can bring down the service, it is inside the calendar. Certificates deserve a line of their own, because they expire on a fixed date and do not consult your calendar: list those that expire inside the window and renew them beforehand.

## The emergency change: a narrow, fast route with a memory
On a stopped day, "only the fix for an incident". The sentence needs a route, or it turns into a back door.

**What it is.** A change that cannot wait because waiting causes **greater** harm than the risk of making it with fewer checks. It serves to repair what is broken, to close a security flaw that is being exploited or to comply with an order that has a legal deadline. "The important customer asked for it" does not qualify.

**How often it happens.** The British financial firms studied by the regulator made more than 33 thousand in 2019, between 3% and 5% of the total. In some firms, they came to almost 20%. They caused a new incident in 1.5% of cases, slightly **less** than the others [@fca2021]. The regulator offers two explanations: the new incident may have been added to the one already open, or teams take more care. The two change the conclusion, and the data do not choose between them.

**What is not waived.** Haste authorises changing the order of some steps, and not removing them. A minimum route, suggested by this lesson:

1. **Whoever is in the incident asks**, with one sentence: what is broken, for whom, and what gets worse by waiting.
2. **Another person checks.** Only one, who did not write the change. Five minutes.
3. **The way back is said aloud beforehand.** If there is none, that changes who decides.
4. **One person with authority approves**, from a list of three names with telephone numbers, valid for that day.
5. **It goes in for a few people first**, whenever the system allows, even in an emergency.
6. **It is recorded at once**, even if only in a message.
7. **It is reviewed by the second working day**: does the fix stay, is it redone properly or does it come out?

The European rule for the financial sector asks for exactly the two ends. The authorities' final draft requires procedures for emergency changes with adequate safeguards, and also that they be documented, re-evaluated, assessed and **approved after** they are made, including workarounds. It also requires independence between those who approve and those who request or carry out [@eba2024, art. 17]. It does not bind Brazilian banks by itself. It is a good model for the text.

**The normal route decides the size of the back door.** The DORA research programme recommends that the ordinary process be so fast and reliable that it serves for emergencies too [@dora2026]. It is the opposite of the custom. Where the normal route takes three weeks, every important change discovers that it is urgent.

**In the Brazilian public service**, Eduardo Sousa described, in a dissertation at the University of Brasília, how a court used to decide. Inside the maintenance window, it was enough to notify the committee. Outside it, if it was an emergency, the manager of the person asking approved it. If it was not, the committee decided. What determined the route was the time of day and the urgency, and **nothing looked at the risk** [@sousa2019, p. 46-48]. The portrait is of one organisation, in 2019, drawn by someone who worked in the field. The question serves all of them: is the manager of the person asking the right one to say whether it really is urgent?

```svg alt="Five steps from top to bottom: second person, way back said aloud, approval, a few people first, review afterwards" legenda="Read from top to bottom. Haste shortens each step and moves part of the checking to afterwards. None of the five disappears."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">What haste may and may not cut</text><rect x="40" y="46" width="344" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="54" y="71" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Second person</text><text x="374" y="71" font-size="15" text-anchor="end" fill="#a9b7c6">5 minutes, never zero</text><circle cx="20" cy="65" r="8" fill="#6aaeff"/><rect x="40" y="94" width="344" height="38" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="54" y="119" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Way back said aloud</text><text x="374" y="119" font-size="15" text-anchor="end" fill="#a9b7c6">before going in</text><circle cx="20" cy="113" r="8" fill="#c084fc"/><rect x="40" y="142" width="344" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="54" y="167" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Approval</text><text x="374" y="167" font-size="15" text-anchor="end" fill="#a9b7c6">one of three names</text><circle cx="20" cy="161" r="8" fill="#facc15"/><rect x="40" y="190" width="344" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="54" y="215" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">A few people first</text><text x="374" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">then everyone</text><circle cx="20" cy="209" r="8" fill="#34d399"/><rect x="40" y="238" width="344" height="38" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="54" y="263" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Review afterwards</text><text x="374" y="263" font-size="15" text-anchor="end" fill="#a9b7c6">by the 2nd working day</text><circle cx="20" cy="257" r="8" fill="#f472b6"/><path d="M20 73V249" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><circle class="pulso" r="5" fill="#fff"><animateMotion dur="4s" repeatCount="indefinite" path="M20 65V257"/></circle></svg>
```

## Two exceptions requested on the same morning
The narrow route has a door, and somebody stands at it. In a fictional chocolate factory, the peak is Easter, 28 March 2027, and changes stop on the 1st. The door belongs to Marcelino, who looks after operations. The team can release and watch **one** exception a day.

On Tuesday 9 March, two requests arrive.

**8.50 am, by phone message.** Gláucia, the commercial director: "I need *take 3, pay for 2* switched on in the online shop today. It's been tested. It's worth £342,000 between now and Easter". Marcelino answers at 9.10: "leave it with me".

**9.30 am, through the form.** Odete, from quality: "Adjustment to the label template. Priority: medium". The system replies: "your request will be assessed within six working days".

The form had a field for attachments and none for the consequence. What mattered was in the attachment. When the product name is long, the printer cuts off the last line of the label. On four of the 120 labels, the line that is cut reads "contains nuts".

### Nobody there wanted to put a person at risk
Gláucia is doing her job. An Easter campaign that starts after Easter is worth zero, and she brings the number ready. Odete followed the rule the factory had taught her, wrote "medium" because "high" needed the signature of a manager who was travelling, and assumed someone would open the attachment. Marcelino does not prefer sales to people. He read one message with a value and a deadline, and one form that talked about a label template.

At 11 am, Odete walks to his office with a bar in her hand. He reads the label twice and turns pale.

The first decision is not about software. Production of the four products stops at once, and the regulatory team is called in to decide what to do about what has already gone out. The second is which of the two changes takes up the day. Marcelino has three answers:

- **The label today, for every product.** It settles the matter. And it touches the printing of all 120 in the week when printing cannot stop.
- **The label today, for four products and one printer**, with a person checking the first boxes. If it fails, four stop, and not 120. The campaign waits until Thursday.
- **Labels stuck on by hand, with no change at all**, and the campaign today. It does not touch the system. It depends on nobody forgetting a box, over three shifts, for nineteen days.

He chooses the second. The price is two days of campaign, about £36,000 by Gláucia's reckoning. He rings her before writing: "I said it could be today, and I was wrong. It will be Thursday, and this is why". She is annoyed, hears the reason and asks what the shop should say to people who have already bought. It is the best question of the morning.

### The list he had never added up
On Friday, Marcelino gathers the season's requests for exceptions.

| Origin | Requests | Approved | Wait for an answer |
|---|---|---|---|
| Commercial | 6 | 6 | An hour or less |
| All the other departments | 8 | 3 | Six working days, mostly |

He does not find a single case of favouritism. He finds two doors. The telephone door lets in whoever has his number. The other has a queue, compulsory fields and no question about who gets hurt. The five refusals were refused **without a conversation**, and he cannot say whether any of them was like Odete's.

What is known about exceptions granted by personal judgement pulls both ways. In fifteen companies that began using a test in hiring, the managers who went against its recommendation more often ended up with worse hires, on average [@hoffman2017]. Against that, an experiment gave half of 428 companies that sell on credit a control for adjusting the score calculated by a machine. Risk improved, and **only** among customers about whom there was hardly any public information. Where there was competition for the customer, those who could adjust ended up with higher risk and sold more [@costello2019, p. 2, 5 and 6]. We read the abstract of the first. Hiring and granting credit are not the same as releasing changes. The lesson's reading is a useful suspicion: Marcelino's judgement is worth more when he knows something the calendar does not, and less when the hurry comes from a contest for sales.

::: exercicio A single door
Rewrite the exception request with four fields at most. It has to serve Gláucia and Odete, and fit into a phone message. Then write the rule that says which of the two goes first.
:::
::: solucao
One version: "1. What happens, and to whom, if we wait until the freeze ends? 2. What breaks if the change goes wrong, and how do we go back? 3. What is the smallest version that solves it? 4. From what time on is it no longer any use?" The rule: "Harm to people goes ahead of money, without comparing amounts. Between two requests of the same kind, the one that loses its point sooner goes first. Everyone gets an answer the same day, with the reason, and the list is visible to every department."

**Marking, from 0 to 5.** The first field asks about the consequence and who suffers it (1). Asks for the way back (1). Asks for the smallest version (1). The rule works without knowing who made the request (1). A no also gets an answer with a reason and a deadline (1). Loses two points for keeping a priority field filled in by the person asking: that is what hid the nuts.
:::

**One step up.** A principal adds up the exceptions by door of entry before debating the criterion. Gláucia, as a director, has another lesson. She never asked to go to the front. She had Marcelino's number, used it, and he answered in twenty minutes because she is who she is. Each of those short cuts taught the factory that important matters arrive by phone. Odete, thinking of whoever would eat the bar, joined the queue. Someone in charge repairs this by using the common door, in full view, the first time she is in a hurry.

## Who writes the calendar, and how it becomes an agreement
A calendar made only by operations has the dates for load and forgets the campaign. Made only by the business, it protects everything. What tends to work is a short sequence, repeated twice a year.

**First, each department brings its dates with the reason.** Without a reason, the date does not go in. "It has always been like that" goes on a separate list, with a deadline for someone to explain it.

**Then operations returns the sum.** With these dates and this window, so many days are left. This is when the conversation becomes serious, because the department that asked for the date sees what it costs its own deliveries.

**After that comes the cutting.** The best criterion for cutting is a question: "last year, what nearly went wrong on that day?" If nobody remembers anything, the date goes down a level.

**Finally, it is published six months ahead, in one place only**, in a format that the tools can read, so that the lock is automatic and does not depend on someone remembering. The tool blocks; the exception still belongs to people.

One rule for living together avoids most of the quarrels: **a new date, asked for at the last minute, counts as a request, and not as a veto.** Whoever forgot the campaign negotiates with whoever already had the window booked.

## The calendar sheet, filled in
One line per date and per service. A fictional case.

| Field | Example |
|---|---|
| Date and reason | 6 December 2027, fifth working day. Salaries |
| Service protected | Salaries coming in, balance, Pix, access to the app |
| What stops | Everything that touches those services, from the 5th to the 6th. Large changes, from the 2nd |
| What goes ahead | Account opening, internal tools, corrections to wording |
| What increases | Capacity reserved from the eve; two more people on call; supplier notified |
| Who may grant an exception | Denise; in her absence, two names, with telephone numbers |
| Source and date read | Labour code, art. 459, and the inspectors' instruction, art. 14; read on 29 December 2026 |
| When to read it again | First week of October, with the payroll department |
| What we will do the next day | Order for leaving the queue, at most 4 a day |

The last two lines are the ones missing from almost every calendar. Without the one for reading again, the sheet ages in silence. Without the one for the next day, the freeze has only changed the date of the problem.

# quebre
## The fence creates the rush it was meant to avoid
The first pass showed the mistake of looking only at the day of the change. There is a second mistake, on the side of those who got the calendar right: thinking that people will behave as before once it is published.

In Kubernetes, each release has a known freeze date. On an ordinary day, about 10 changes per release become ready. In the last 48 hours before the gate closes, about 70 do. In one of the releases, the freeze was put back by two weeks. The rush moved with it: 48 changes in the week of the old deadline, 110 in that of the new one [@adejumo2026, p. 5]. It is the cleanest evidence I found that the deadline **causes** the pile-up.

Changes from the last week had a problem found after the release 2.5 times more often than earlier ones. The natural hunch is that people in a hurry write worse. The authors tested that hunch and three others, and none explained more than a little. Following each change for the same 180 days, the total number of problems was similar. What changed was **when** they appeared: a change that went in late had less time to be tested before reaching people [@adejumo2026, p. 5-6].

Carry that over to the bank. The change that goes in on the last permitted day, at 5pm, is not necessarily badly made. It is the least observed of all, and it will spend the whole peak live. **The calendar's gate should close one window's distance from the critical day, and the last week's queue needs a daily limit.** Without the limit, the calendar trades scattered changes for a batch at the door.

::: limite One project, one preprint
It is a single project, with strong automated tests and a strict rule, and the text is from December 2026, not yet published in a journal. The authors warn that a small difference in quality cannot be ruled out, and that part of the analysis was decided after seeing the data.
:::

## January: what is known and what is repeated
"The worst day is the first one after the freeze." The sentence goes round every operations team, and the sum in the previous section shows why it **may** be true. I went looking for the measurement.

I did not find in this search a peer-reviewed study that follows incidents before, during and after a freeze, with a comparison. What exists is in pieces:

- The pile-up is admitted by those who freeze. The team at Prime Video, from Amazon, writes that the pauses for each live broadcast delay deliveries, create an accumulation of pending changes and require special handling for urgent ones [@kurup2026, p. 1].
- The pause is common. In a December 2026 survey of 100 large American companies, 46% had frozen their non-emergency changes [@techtarget2026]. The people asking sell a tool for incidents, and the survey does not say what happened afterwards.
- Smaller and more frequent batches go together with more success, in the British regulator's survey [@fca2021]. It is a correlation: the more modern firms do both things.
- In Firefox, moving to short cycles did not significantly increase the defects noticed after release, and they were fixed faster [@khomh2012].

So treat the "January effect" as a good hypothesis, with a known mechanism and an unknown size. Your company can measure its own in an afternoon. An exercise below shows how.

## The 52% that does not prove what it seems to prove
Meta's number is the most quoted on the subject: 42% more changes and 52% fewer outages at the end of 2023, compared with the end of 2022. Read it like someone reviewing a paper.

**It is a before and after, with no comparison group.** Between one winter and the next, the traffic, the teams, the products and the other controls changed. The article does not isolate the risk score [@mockus2025, p. 211:17].

**Those who measure are those who built it.** The authors belong to the company and took part in the construction. The text says so, and uses the word "enormously" for its own success.

**A risky change held back does not vanish.** If it went in during January and broke in January, the winter's count does not see it. The article itself says that short pauses serve mainly to **postpone** the outage until there are people to fix it [@mockus2025, p. 211:19].

**What survives the criticism** is the analysis of the past: with the same amount held back, the calculated score catches many more dangerous changes than the experts' list. That is a fair comparison between two ways of choosing. It does not say how much harm is avoided by using them.

## December 2021: the fix that could not wait
In December 2021, an extremely serious flaw was disclosed in a logging library widely used in companies' Java programs. Its severity score was 10, the maximum [@apache2021]. The British security centre advised looking for signs of attack from 10 December onwards and revised its alert on the 13th, 14th, 15th, 16th, 17th, 18th and 20th [@ncsc2021]. Think of those dates beside the Brazilian calendar: the window of the second instalment of the 13th salary.

There was an instructive complication. The first corrected version was incomplete in certain configurations, and another came out. Then one more flaw appeared, and a third came out [@apache2021; @ncsc2021]. Those who froze with no emergency route were left exposed. Those who opened the route made **three** changes in the middle of the forbidden window.

Three rules come out of the episode:

- **The calendar has to say beforehand what overrides the calendar.** Security that is being exploited now is a written reason, and not an argument at 11pm.
- **An emergency seldom comes alone.** Keep people in reserve for the second and the third.
- **Knowing where the part is counts for more than running.** Those who had a list of the programs using the library changed only what was necessary. Those who did not changed everything, in the wrong week.

## Pix has no Carnival Monday
A bank that was born closing at 4pm carries the habit of making changes "when it closes". The Pix rules define instant payment as available 24 hours a day, on every day of the year [@bcb1]. The central system has a minimum availability of 99.90%, over an average of three months, and ended 2025 at 99.98% [@bcbspi2025, p. 18]. In Open Finance, the rule is explicit: **planned** stoppages also count as downtime [@in615]. Giving notice is respect for the customer. It is not a discount in the sum.

And the centre fails too. On 19 January 2026, a Monday, the directory that translates keys into accounts was down from 2.31pm to 3.10pm, because of internal problems, according to the central bank [@istoe2026]. That is 39 minutes. I do not know whether a change was involved, and the statement does not say. For anyone with a wave under observation that afternoon, the lesson is another one: **your dashboard went red through no fault of yours.** Anyone who does not compare the new with the old in the same minute would have rolled back a good change.

## Medicine has discussed this for decades, and has not closed the account yet
The question "is it dangerous to do this close to the weekend?" has a huge literature in hospitals. It teaches humility.

Paul Aylin and colleagues examined 4.1 million **planned** operations in England. The risk of dying within 30 days was higher the later in the week: 44% higher on Friday than on Monday, in adjusted odds. The reasoning is that of the window. Serious complications appear in the first 48 hours, and for those operated on on a Friday they fall at the weekend [@aylin2013]. It is change C from the first pass, with a patient in place of the system.

It looks settled, and it is not. The study uses administrative data. Different patients may be booked on different days, and the authors themselves discuss how much of that the adjustment reaches. A meta-analysis of 97 studies of admissions found a risk 19% higher at the weekend. When it split them by difference in staffing levels, the risk remained higher in every group [@pauls2017]. The obvious explanation, lack of staff, did not account for it alone.

And there is the yearly changeover of trainee doctors, all in the same month. A review of 39 studies found mixed results, with the better-quality work more often showing higher mortality and lower efficiency at changeover time [@young2011]. It is the equivalent of changing the on-call team on the eve of the peak.

What to take to the calendar: **a measured effect is not an understood cause.** The rule "nothing on Fridays" may help for different reasons: fewer people, more tired people, harder changes left until last. If the reason is people, the solution is a rota, and it works on Tuesdays as well. In programming, the study that became famous for linking the day of the week to fixes found patterns in two projects [@sliwerski2005]. It does not authorise a general rule.

## The calendar also hands out power
A rule with exceptions has a counter, and the counter has a queue. It is worth looking at who gets through.

At Meta, 16% of changes were held back in the 2023 pause, and 5.7% of all of them went in after the person had written a justification [@mockus2025, p. 211:17]. In other words, about a third of those held back got through. It may be a sign of good sense, because the author knew something the score did not see. It may be a sign that any sentence will do. The article does not say what happened to those changes, and that is the question to ask about yours.

Three questions reveal whether the exception has become a privilege. **Who asks?** If it is always the same two departments, they plan badly or have more say. **Who gets a no?** An empty list of refusals, in a year, recalls the committee that approves everything, already discussed in [aula:bigbang]. **What happened next?** Exceptions that went well teach that the date could have been smaller. Those that went badly teach the opposite. Without the record, they teach nothing.

The reverse effect exists too. In some companies, "we are in a freeze" becomes the answer to any awkward request, from November to February. The published calendar, with an end marked on it, protects the company from both: from those who break it and from those who hide behind it.

## Who pays for the stopped days
**Those on call.** The freeze is sold as rest for the team. It may be. It may also concentrate the whole of Christmas on three people, with no changes and with a peak. Ask who worked the last two Decembers. If the list is the same, the calendar has an invisible owner. The rules on working hours and rest apply on those days, and are in [aula:sustentavel].

**Those waiting for the fix.** A six-week pause puts off the new feature. It also puts off the repair of the button that a screen reader cannot read. For those who depend on it, the freeze is the defect going on. Put a line on the sheet with the fixes that got stuck, and whom they affect.

**Those with another calendar.** The list of critical days reflects whoever wrote it. The religious festivals of minorities, the payment of a social programme, a region's harvest and a university's enrolment are peaks for someone. Customer service knows which ones they are. The payroll department does not.

**The third party who has not read your sheet.** The British regulator reports that suppliers often do not communicate their own changes, and that 22% of the incidents at third parties, in 2019, came from a change of theirs [@fca2021]. Your stopped day may be the supplier's maintenance day. Ask for their calendar in the contract.

## When not to freeze
- **When no service has a peak.** If the worst day has the traffic of a good day, the rule only costs.
- **When the change reduces the risk of the peak.** One that increases capacity or repairs the defect that appeared in the last peak should go in **before** it, with time to spare. Freezing too early traps it on the wrong side.
- **When you know how to go back in seconds and to go in for 1%.** The window shrinks, and the calendar shrinks with it.
- **When there is hardly a free day left.** If the sum shows less than a third of the days, the answer is not to protect more days. It is to make changes smaller, separate services and shorten the way back.

# agora
## Exercises, from a finger on the calendar to proof
::: exercicio 1. June 2027
1 June 2027 is a Tuesday, and there is no national holiday before the 8th. (a) Which is the fifth working day by the labour inspectors' count? (b) If the company pays by crediting an account and the bank does not process payroll on Saturdays, on which day should traffic rise? (c) Can a change with four days of watching start on 1 June?
:::

::: solucao
(a) Tuesday 1, Wednesday 2, Thursday 3, Friday 4, Saturday 5. It is Saturday the 5th. (b) The money has to be available by the 5th, so the tendency is to credit it on Friday the 4th. (c) The window runs from the 1st to the 5th and touches both. It cannot, if the service is payments. The calendar should protect from Thursday the 3rd to Saturday the 5th, and the change can start on Monday the 7th, if the 7th is free for that service.
:::

::: exercicio 2. Postpone, or go in with care?
A failure on the day of the 13th salary costs your service eight times as much as on an ordinary day. The change is ready, and if it goes in today 10% of its defects would appear on that day. If it waits, it goes in with a batch that makes it 60% riskier, and the wait costs the equivalent of 20% of the average harm. (a) What does the sum say? (b) What value of $H$ would leave the two options level? (c) What would you do to change the sum without touching the date?
:::

::: solucao
(a) Left-hand side: $1 + 0.10 \times 7 = 1.7$. Right-hand side: $1.6 + 0.2 = 1.8$. Going in today comes out slightly better, and the difference is too small to decide on its own. (b) $1 + 0.1(H-1) = 1.8$ gives $H = 9$. (c) Reduce the mixture: make sure it leaves the freeze alone, with $g$ close to 1. Then postponing costs $1.2$ and wins comfortably. Or go in for 5% of people today, which divides the harm without changing the chances.
:::

::: exercicio 3. The January queue
The team gets 4 changes ready per working day and can release and watch 5. The freeze lasts 20 working days. (a) How many working days until the queue is empty? (b) The manager proposes releasing 20 a day in the first week. What happens to the risk? (c) What fraction of the year can this team spend frozen without the queue growing for ever?
:::

::: solucao
(a) $\rho = 0.8$, and $20 \times 0.8/0.2 = 80$ working days, four months. (b) With 20 a day, the queue of 80 disappears in a week. Each incident now has 20 suspects, and with a 1.6% chance per change the chance of at least one incident a day goes to $1-0.984^{20} \approx 28\%$, against 8% with five. And the team can watch only 5: the other fifteen go in with nobody looking. (c) Less than $1-0.8 = 20\%$ of working days, about 50 days. The strict calendar in the "Watch it unfold" section closes 160.
:::

::: exercicio 4. Measure your January effect
You have three years of records: the date of each change, the date of each incident and, for some of them, the change that caused it. The freeze runs from 15 December to 5 January. What comparison do you make to find out whether the period afterwards is worse, and what mistake do you have to avoid?
:::

::: solucao
Compare the rate of incidents **per change** and **per day** in the three weeks after the freeze with that of the same number of weeks in another month without a pause, such as August. The two rates answer different questions. If the rate per day rises and the one per change does not, the problem is volume. If the one per change rises, there is mixing or haste.

Mistakes to avoid. Counting only incidents with an identified change: in January the team is busier and fills in less. Comparing with December, which was stopped. Forgetting that use also comes back in January, as at Slack: separate the load incidents. With three years, the numbers are small; show the count, and not only the percentage.
:::

::: exercicio 5. Two short freezes or one long one?
Using this lesson's queue model, compare a freeze of $T$ days with two of $T/2$, separated by enough time for the queue to clear. Show that the total recovery time is the same, and that the accumulated waiting of the changes falls by half.
:::

::: solucao
The recovery time is $T\rho/(1-\rho)$, proportional to $T$. Two periods of $T/2$ add up to the same total.

The accumulated waiting is the area under the queue's curve. In a freeze of $T$ days, the queue rises from 0 to $\lambda T$ and then comes down to 0 in $T\rho/(1-\rho)$ days. It is a triangle of height $\lambda T$ and base $T + T\rho/(1-\rho) = T/(1-\rho)$. The area is $\dfrac{\lambda T^2}{2(1-\rho)}$. With $T/2$, each triangle has a quarter of the area, and two add up to half. Waiting grows with the **square** of the duration. It is the mathematical argument against a single end-of-year freeze: three short pauses around the dates wait less than one long one over all of them.
:::

::: exercicio 6. The calendar of someone who is not a bank
Choose a service from outside the financial sector: a university's enrolment, appointments at a health centre or a theatre's ticket sales. Write down three critical dates, say for each one whether the reason is more people, a smaller team or no second chance, and name one date that only customer service would know.
:::

::: solucao
An example with the health centre. **The first day on which the month's appointments open**: more people, and no second chance, because the slots run out. **The week of the vaccination campaign**: more people, at concentrated times. **Between Christmas and New Year**: a smaller team to fix things, with normal or low traffic; an on-call rota solves it better than a pause.

The date that only customer service knows: the day when the bus from the rural area comes. On that day, half an hour of downtime costs the whole journey of those who came. No law, no dashboard and no accounting schedule shows it.

A weak answer lists public holidays. A good one says **for whom** the day is critical.
:::

```svg alt="One large triangle above and two small ones below, with half the height and half the base each" legenda="Height is the number of changes in the queue; the area is the waiting added up. Each small triangle has a quarter of the area of the large one."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="200" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Splitting the freeze halves the wait</text><path d="M30 120H388M30 240H388" stroke="#a9b7c6" stroke-width="2"/><path d="M40 120L130 56L310 120Z" fill="#fb8b8b" opacity=".85"/><text x="318" y="84" font-size="15" text-anchor="start" fill="#fb8b8b">one long</text><path d="M40 240L85 208L175 240ZM205 240L250 208L340 240Z" fill="#34d399" opacity=".85"/><text x="200" y="184" font-size="15" text-anchor="middle" fill="#34d399">two short</text><text x="40" y="140" font-size="15" text-anchor="start" fill="#a9b7c6">queue over time</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">Area = total waiting</text></svg>
```

## A qualifying case: the week of the 20th
::: exercicio 7. A case for a qualifying examination
**The facts.** Banco Alameda, which is fictional, is in the third wave of the migration. It is Thursday, 16 December 2027. The calendar has stopped the payment services from the 16th to the 21st.

1. At 9am, the team discovers that the new system rounds down the interest on one investment. The average difference is 3 cents per customer, for 210 thousand customers. The statement goes out on the 31st.
2. At 10am, the supplier of the access library publishes a security fix, score 9.1, "with no known exploitation".
3. The sales department asks for the new card limit, already tested, to be switched on on the 17th, as promised in the Christmas campaign.
4. The queue has 74 changes ready. The team releases and watches 5 per working day, and 4 become ready.
5. The maintenance contract for the old system provides for a supplier stoppage in the early hours of the 19th, notified in October to the email address of someone who has left.
6. This week, those on call are the same three people as last year.
7. In 2026, going back on a change on the 18th took 50 minutes. This year's rehearsal gave 9.

**The question.** What goes in, what waits, and what do you do with the following week? One page for Denise, with the reason for each line.
:::

::: solucao
**The rounding waits.** It is a real defect, with 210 thousand people. The harm does not grow before the 31st, and it can be corrected with an adjustment before the statement. It goes in on the 22nd, the first free day, with the recalculation checked. It is worth telling the department that issues the statement today. Anyone who treated it as an emergency because of the number of customers confused size with urgency.

**The security fix is the difficult decision.** Two answers pass. *Go in now*, for a few first, because the part protects access and the score is high; it requires the way back to be rehearsed for this part, and not in the 9-minute general rehearsal. *Wait until the 22nd with protection in place*: block the route of attack by configuration, watch for attempts and write down the trigger: "if known exploitation appears, it goes in within two hours". What does not pass: waiting without a trigger. The past shows that "no exploitation" changes in a day.

**The card limit does not go in switched on for everyone.** It is not an emergency. A campaign promise is a cost, and not a greater risk. The alternative: switch it on for a small list, or honour the promise through customer service until the 22nd. It is also necessary to ask how the campaign was booked without reading the calendar. The answer is about process.

**The supplier's stoppage is the find in this case.** It falls in the early hours of the 19th, the eve of the peak, on the system the way back points to. If the way back is needed at that hour, it does not exist. Ring today and ask for a postponement; if that is impossible, nothing that depends on that way back stays under observation on the 19th. Change the address for notices to a team mailbox.

**The queue of 74** grows by 4 per working day during the pause. At a pace of 5, it takes more than 74 working days to clear. Releasing everything on the 22nd is the worst way out. A good page proposes three queues: those that reduce risk first; the small ones, at the normal pace; and those that nobody needs any more, which leave the list. Asking one by one usually removes several.

**The three people.** Rotate now, by name. A tired team worsens the chances of every decision above.

**Marking criteria.** Did it separate urgency from size? Give the security flaw a written trigger? Find the conflict between the way back and the supplier's stoppage? Do the sum for the queue? Tell a promise from a risk? Deal with the on-call rota? Say what fact 7 proves and what it does not: 9 minutes is a rehearsal, without a peak? Anyone who answered "everything waits, it is a stopped day" followed the sheet and did not read the facts.
:::

## A research project that fits in one semester
**Question.** After an announced freeze, do the changes of the first open day cause more problems than those of an ordinary day, per change?

**Material.** Open projects that freeze on published dates and record each change. The Kubernetes study published its data and programs, and looked at the rush **before** the gate. What matters here is the other side: the first week after it reopens.

**Method.** For each reopening, compare the changes of the first three days with those of ordinary days in the same cycle. Follow them all for the **same** number of days from when they went in, so as not to repeat the mistake that the original study points out. Adjust for size, kind and author. As a control, invent a false reopening in the middle of the cycle and check that it shows no effect.

**What to publish.** The plan before the data, the list of changes and the result, even if it is null.

**Threats.** An open project has no customers waiting and no peak of use. A "problem" here is a change that was reverted or fixed later, and many failures are never linked to their origin. A null result with few reopenings says little.

## For Monday: the calendar in an hour
1. **Ten minutes.** Choose **one** service. Write down the dates on which a failure in it is much worse. For each one, say why: more people, a smaller team or no second chance.
2. **Ten minutes.** Send the list to three people: customer service, payroll or finance, and the largest supplier. Ask what is missing.
3. **Fifteen minutes.** Take the last twenty defects caused by a change and see in how many days they were noticed. Use the 80%.
4. **Ten minutes.** Mark the windows on a calendar and count the days that are left. If it is less than a third, separate by kind of change before publishing.
5. **Ten minutes.** Write the emergency route in seven lines, with three names and telephone numbers.
6. **Five minutes.** Write the first line of the next day: how many changes leave per day, and in what order.

# lembrar
## What is firm and what is a bet
**It is firm**, because it is a rule read at the source on 29 December 2026: the monthly salary by the fifth working day, with Saturday in the inspectors' count; the remainder of the 13th salary by 20 December; the FGTS by the 20th; Pix available all the time. Rules change. The date of reading is part of the statement.

**It is firm**, because it has been proved, within the assumptions of the model: the queue takes $T\rho/(1-\rho)$ to clear; waiting grows with the square of the duration; postponing pays when $1+a(H-1)$ is more than $g+e$.

**It has been measured, in one place**: the rush follows the deadline, and the late change is less tested, and not worse, in Kubernetes; the risk score chooses better than the experts' list, at Meta; the risk form hardly told anything apart, at ING.

**It is a bet**: that the first day after the freeze is the worst; that three levels are better than two; that protecting the eve pays for every service. They are reasonable practices, waiting for someone to measure them.

## Stop the clock, or learn to walk in the rain?
::: debate Three positions on the stopped days
**"Stop everything."** Those who live from operations at the end of the year point out that the short rule is the only one that gets followed at two in the morning. An exception causes an argument, and an argument causes a mistake. They are right when going back is slow, the team is small and there is only one service.

**"A freeze is a symptom."** Those who defend continuous delivery say that an organisation that is afraid of change in December ought to be afraid all year. The way is to make each change smaller until it is no longer frightening. The DORA programme maintains that heavy approvals lead to larger and less frequent batches, with more risk [@dora2026]. They are right about the cause. They underestimate the customer who is paid today.

**"Freeze the risk, and not the calendar."** This is the position of Meta and of the Prime Video team: let through what is safe and hold back the rest [@mockus2025; @kurup2026]. They are right when there are data to say what is safe. The ING result warns that the score the company already uses may not know.

This lesson's position is a sequence. Start with the short rule, for one service, on a few days. Meanwhile, measure your classification of risk. Release by risk when it has proved that it gets things right. And spend what you saved in waiting on shortening the way back, which is what really makes the calendar shrink.
:::

## Open problems
**How much of the gain from a freeze is postponement?** **How to investigate:** record the fate of each change held back: did it go in later, change, or get abandoned? And whether it caused a problem afterwards. **Data:** the change queues of several companies, with the same definition of an incident. **Threat:** only those with good records take part, and those with good records tend to have good operations.

**Does the calendar protect, or does it move the harm to people who are not on it?** **How to investigate:** cross complaints by municipality and date of local holiday or payment with the bank's stopped days. **Threat:** complaints measure those who know how to complain, the subject of [aula:audiencia].

**Can the window be learnt?** The curve of when defects appear varies by kind of change. **How to investigate:** estimate one curve per kind and simulate calendars with different windows. **Threat:** the date on which the defect was *noticed* depends on someone looking, and during the freeze people look less.

## What would make this lesson change its advice
Two results would change the text. If a study with a comparison showed that freezing increases the total harm, adding the before and the after, the advice would become "only the day, only the service, and nothing more". If salaries came to be paid on scattered days, which instant payment already allows, half of this table would lose its meaning. The second change does not depend on technology. It depends on those who pay.

## If you keep five sentences
- Say which service, which reason and until when. "December" is not a rule.
- The hour of the day exposes more people than the day of the week.
- The gate closes before the peak, one window away, and not on the eve.
- The day after the freeze is also a critical day.
- An emergency has a written route, a second person and a review afterwards.
