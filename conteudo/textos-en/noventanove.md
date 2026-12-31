# ideia
## One more nine does not add: it divides by ten
Fausto offered "one more nine" the way people offer a topping on ice cream. The ladder of nines misleads because the part that matters is the part that is **missing**. From 99% to 99.9%, what may be missing falls from 1% to 0.1%. From 99.9% to 99.99%, it falls to 0.01%. Each rung divides the downtime by ten, and nearly always multiplies the work.

::: definicao Availability, shortfall and number of nines
Over a window of length $J$, with $P$ of downtime, **availability** is $A = 1 - P/J$ and the **shortfall** is $u = P/J$.

The **number of nines** is $n = -\log_{10} u$. With $u = 0.0001$, there are 4 nines.
:::

The formula has an unexpected use: it allows fractional nines. Barra Alegre's 20-minute stop gives 3.3 nines in the monthly count and 4.4 in the yearly one. The same morning, at the same bus stop, moved by more than a nine because someone changed the denominator. **The window is worth a nine.** From month to year, the time that fits in the same percentage is multiplied by twelve, and twelve is a little more than ten.

That is the sentence to keep from this lesson. Whoever accepts "99.99% per year" instead of "99.99% per month" has accepted, in downtime taken all at once, something close to "99.9% per month".

## Inside the percentage there are two questions
A fraction of downtime can be born in two ways: stopping often and coming back quickly, or hardly ever stopping and taking a long time to return. Jim Gray, in a 1985 technical report that shaped a generation, writes availability with the two parts kept apart [@gray1985, p. 1]:

$$ A = \frac{\text{MTBF}}{\text{MTBF} + \text{MTTR}} $$

MTBF is the mean time between failures. MTTR is the mean time to repair. Reliability is failing seldom. Availability is being there when needed, and it accepts failures, provided they are short.

| Whoever promises 99.99% may be offering | Who feels it |
|---|---|
| A pause of 8.6 seconds a day | Someone in the middle of a purchase |
| A pause of 1 minute a week | Almost nobody, with luck |
| A stop of 52.6 minutes a year | The whole city, in one morning |
| A stop of 8.8 hours every ten years | The newspapers |

The four rows carry the same number. They are four different services, with different teams, costs and apologies. The percentage added the two questions together and threw away the answer to each. So the question that follows the window is: **how many times, and how long was the worst?**

```svg alt="Four one-year bars with the same downtime: many thin marks per day, marks per week, twelve per month and one single block" legenda="The coloured area is the same in all four rows, and widths are exaggerated so you can see them. What changes is how it is gathered."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">one year at 99.99%, four times</text><text x="20" y="52" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">8.6 s a day</text><rect x="20" y="60" width="360" height="20" rx="4" fill="#17202c"/><rect x="22.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="28.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="34.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="40.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="46.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="52.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="58.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="64.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="70.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="76.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="82.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="88.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="94.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="100.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="106.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="112.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="118.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="124.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="130.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="136.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="142.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="148.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="154.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="160.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="166.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="172.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="178.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="184.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="190.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="196.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="202.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="208.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="214.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="220.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="226.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="232.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="238.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="244.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="250.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="256.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="262.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="268.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="274.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="280.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="286.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="292.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="298.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="304.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="310.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="316.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="322.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="328.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="334.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="340.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="346.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="352.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="358.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="364.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="370.2" y="60" width="1.6" height="20" fill="#34d399"/><rect x="376.2" y="60" width="1.6" height="20" fill="#34d399"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 70H380"/></circle><text x="20" y="100" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">1 min a week</text><rect x="20" y="108" width="360" height="20" rx="4" fill="#17202c"/><rect x="25.1" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="38.9" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="52.8" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="66.6" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="80.5" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="94.3" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="108.2" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="122.0" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="135.8" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="149.7" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="163.5" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="177.4" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="191.2" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="205.1" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="218.9" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="232.8" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="246.6" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="260.5" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="274.3" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="288.1" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="302.0" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="315.8" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="329.7" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="343.5" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="357.4" y="108" width="3.7" height="20" fill="#6aaeff"/><rect x="371.2" y="108" width="3.7" height="20" fill="#6aaeff"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 118H380"/></circle><text x="20" y="148" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">4.4 min a month</text><rect x="20" y="156" width="360" height="20" rx="4" fill="#17202c"/><rect x="31.0" y="156" width="8" height="20" fill="#facc15"/><rect x="61.0" y="156" width="8" height="20" fill="#facc15"/><rect x="91.0" y="156" width="8" height="20" fill="#facc15"/><rect x="121.0" y="156" width="8" height="20" fill="#facc15"/><rect x="151.0" y="156" width="8" height="20" fill="#facc15"/><rect x="181.0" y="156" width="8" height="20" fill="#facc15"/><rect x="211.0" y="156" width="8" height="20" fill="#facc15"/><rect x="241.0" y="156" width="8" height="20" fill="#facc15"/><rect x="271.0" y="156" width="8" height="20" fill="#facc15"/><rect x="301.0" y="156" width="8" height="20" fill="#facc15"/><rect x="331.0" y="156" width="8" height="20" fill="#facc15"/><rect x="361.0" y="156" width="8" height="20" fill="#facc15"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 166H380"/></circle><text x="20" y="196" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">52.6 min at once</text><rect x="20" y="204" width="360" height="20" rx="4" fill="#17202c"/><rect x="150.0" y="204" width="96" height="20" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20 214H380"/></circle></svg>
```

## The same 99.99% can be design, contract, target or measurement
The lesson [aula:fatohipotese] separates the types of sentence. Here a real example fits, from documents opened on 30 December 2026. Amazon's storage service S3 appears in a technical guide as **designed for** 99.99% availability of objects "over a given year" [@awss3]. The contract for the same service promises to return part of the price when the **monthly** percentage falls below 99.9% [@awss3sla].

There is no contradiction and no trick. They are two sentences for two uses. The first tells the intention of those who designed it. The second says from which point the supplier pays. Whoever copies the 99.99% into an investment case and calls it a guarantee has swapped the type of the sentence, **and** the window, in the same line. The monthly 99.9% allows 43.2 minutes in the month. The yearly 99.99% allows 52.6 in the whole year.

A third number is missing, which neither document brings: what it actually was, last year, for an account like yours. That is the measurement, and it alone answers "so, does it work?".

The same guide speaks of 99.999999999% durability. Those are eleven nines, and another quantity: the chance of **not losing** an object in a year, and not that of reaching it now. A file can be perfectly safe and out of reach for an hour. Swapping one for the other in a presentation adds seven nines by mistake.

## A nine of what: the same word in three counts
The question about what is being divided is still missing. "99.9%" can be a fraction of three things:

| What is counted | What the sentence promises | Where it misleads |
|---|---|---|
| Minutes | In 999 of every 1,000 minutes there was a service | The empty small hours weigh the same as 7 am |
| Requests | 999 of every 1,000 questions got an answer | Heavy users vote a thousand times |
| People | 999 of every 1,000 people were served | Someone who lost a single request may count as served |

None is the right one. For a security camera, the minute is honest, because nobody knows in which of them something will happen. For the bus timetable, the request comes closer to life. For a benefit people claim once a year, only the person makes sense.

The choice has an effect on the work. A team measured by minutes repairs in the small hours with the same urgency as at 7 am. Measured by requests, it protects the peak, and may leave the small hours for later. Measured by people, it goes after those who were left out. **Choosing the count is choosing whom the team will serve first.**

## "Sounds wonderful", wrote Gray, more than forty years ago
The habit of impressing with percentages is old, and so is the criticism. Gray says that the well-managed transaction systems of his day failed every two weeks, for about ninety minutes. That gives 99.6%. The number "sounds" wonderful, he writes, and hospitals, steel mills and users of electronic mail do not agree [@gray1985, p. 1]. He adds a detail the percentage hides: the stop tends to come at the busiest hour.

On the other side stood the telephone. Bev Littlewood and Lorenzo Strigini report that the Bell system's exchanges, in the United States, met the requirement of at most 3 minutes down per year, until the great outage of January 1990 [@littlewood1993, p. 7]. That is roughly how "five nines", or 5.3 minutes a year, became a symbol of seriousness. Notice that the requirement was stated in **minutes per year**, and not as a percentage. Those who had to meet it spoke in time.

## What belongs to the neighbouring lessons
Choosing the target, and what to do when it runs out, belongs to [aula:slo]. The acronyms and the decision behind each are in [aula:slxkpi]. Credit, penalty and the three counting rules, by broken minute, by whole minute and by requests, are in [aula:sla], with the proof that the window changes who gets punished. The clauses of Pix, Brazil's instant payment system, and its rolling three-month window are in [aula:metricapix]. The effect of many calls in sequence is in [aula:cauda].

Here the question comes earlier: **someone said a number with nines in it. What exactly was said, and what would it take to believe it?**

# imagine
## The two chemists get the shape right and hide the city
**Where they work.** Fifteen minutes a day and three and a half days a year add up to nearly the same: 91 and 84 hours. The difference lies in how the time gathers. For someone who needs medicine, ninety hours in fifteen-minute pieces are a nuisance. The same hours in one block are a danger.

**Where they mislead.** A closed chemist shows its door. Whoever arrives knows at once that it is closed. A stopped app often shows the last good screen, with yesterday's timetable. The person at the stop does not see "closed": they see a bus that does not come. Ten minutes of a wrong screen can cost more than ten minutes of a blank one, and neither report tells them apart.

**What they hide.** Next to each chemist there is another. If the one on the corner closes, you walk two streets. The question the story does not ask is: **who has somewhere else to go?** When the bus app stops, people with a car lose a convenience, and people who depend on the 5.40 bus lose the day's work. The percentage is the same for both.

# preveja
## We predict that every nine is worth the same
Most people feel the climb from 99% to 99.9% and the one from 99.99% to 99.999% as similar steps. Count them in hours per year given back to users:

```svg alt="Three bars: 78.8 hours, 7.9 hours and 47 minutes" legenda="Compare the lengths. Each rung gives back a tenth of the one before."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">time given back per year by each nine</text><text x="20" y="56" font-size="15" fill="#e6edf3" text-anchor="start">99% to 99.9%</text><rect x="20" y="64" width="260" height="24" rx="3" fill="#34d399"/><text x="290" y="82" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">78.8 hours</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 76H280"/></circle><text x="20" y="108" font-size="15" fill="#e6edf3" text-anchor="start">99.9% to 99.99%</text><rect x="20" y="116" width="26" height="24" rx="3" fill="#facc15"/><text x="56" y="134" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">7.9 hours</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 128H46"/></circle><text x="20" y="160" font-size="15" fill="#e6edf3" text-anchor="start">99.99% to 99.999%</text><rect x="20" y="168" width="2.6" height="24" rx="3" fill="#fb8b8b"/><text x="32.6" y="186" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">47 minutes</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 180H28"/></circle></svg>
```

The first rung gives back 78.8 hours. The second, 7.9. The third, 47 minutes. Each later one costs more and delivers ten times less.

There is a well-studied relative of this illusion. Ola Svenson asked people to judge how much time is gained by going faster. They go wrong in a regular way: they look at the proportion of the increase and not at the share of time that is left. The error also appeared in decisions about which of two clinics to reorganise so as to free more of the doctors' time [@svenson2008]. Gabriella Eriksson, Ola Svenson and Lars Eriksson repeated the idea in a driving simulator. Even while driving and feeling time go by, participants kept getting it wrong [@eriksson2013, p. 492].

None of these studies asked about nines. The link is ours, and the repair holds for both cases: **convert to time before comparing.** "One more nine" is a proportion. "Forty-seven minutes a year" is something you can set beside a price.

## We predict that two copies add up their nines
The reasoning is common and looks mathematical. One machine is down 1% of the time. Two machines, either of which will do, only stop together: 1% of 1% is 0.01%. Two nines have become four.

The sum is right **if** one stopping tells you nothing about the other. Suppose one stop in ten comes from a common cause: the same update, the same cable, the same expired certificate. Then

$$ u = 0.1 \times 0.01 + (0.9 \times 0.01)^2 = 0.001 + 0.000081 \approx 0.0011. $$

| Share of stops in common | Availability of the pair | Downtime per year |
|---|---|---|
| None | 99.99% | 53 minutes |
| 1 in 100 | 99.98% | 1 h 44 min |
| 5 in 100 | 99.94% | 5 h 10 min |
| 10 in 100 | 99.89% | 9 h 28 min |

A pinch of common cause ate a whole nine, and what remains hardly depends on the second machine: it comes from the part the two share. The model is the shortest possible, made by us.

The pinch exists. Daniel Ford and colleagues followed for a year dozens of groups of Google storage machines, with 1,000 to 7,000 machines each. About 37% of failures came in **bursts**, with at least two machines falling almost together [@ford2010, p. 2, 5]. Anyone who calculated the availability of the data while pretending independence erred on the high side by at least two orders of magnitude: a hundred times too optimistic, and in one of the schemes, a hundred million [@ford2010, p. 11].

When a supplier explains its nines by the number of copies, the question is: **what do the copies have in common?** The design that separates those causes is in [aula:regiao].

## We predict that the machine is to blame
A stop, in the imagination, is a burnt-out part. Gray classified the failures reported across more than 2,000 systems over seven months. Administration, which includes operating, configuring and maintaining, accounted for 42%. Software, for 25%. Hardware, for 18% [@gray1985, p. 2-3]. These were systems from a single manufacturer, built to tolerate a broken part, and he warns that some failures go unreported.

Thirty-three years later, Justin Meza and colleagues looked at seven years of incidents in the network of Facebook's data centres. Among documented causes, the most common was **maintenance**, at 17%. Human errors appeared twice as often as hardware faults [@meza2018, p. 6].

The two studies are separated by company, era and machine, and land near the same place. The consequence for the contract is direct. The clause that says "except scheduled maintenance" does not exclude a small technical part. It may exclude the most common cause of downtime. In the short part, four hours left out of the count turned 99.9% into 99.34%.

# rodar
## A true 99.99% breaks 99.99% in nearly half the years
Imagine an honest supplier. In the long run, counting decades, it is down exactly 0.01% of the time. It signs 99.99% per year. In how many years will it fall short?

Intuition answers "almost never, that is its average". The average is the problem: half of life happens on one side of it and half on the other. The program assumes that stops arrive at random and last a variable time, with the mean shown. Each row is an average length of stop. The three columns are three suppliers: one that has exactly what it promises, one twice as good and one four times as good.

```python rodar
from math import exp


def goes_past(limit, stops, mean):
    """Chance that the stops add up to more than the limit."""
    x = limit / mean
    total, chance_n, inside, term = 0.0, exp(-stops), 0.0, exp(-x)
    for n in range(1, 200):
        chance_n *= stops / n
        inside += term
        term *= x / n
        total += chance_n * inside
    return total


allowed = 525_600 * 0.0001
for mean in (5, 15, 60):
    row = []
    for slack in (1, 2, 4):
        truth = allowed / slack
        row.append(f"{goes_past(allowed, truth / mean, mean):4.0%}")
    print(f"stops of {mean:2} min:", *row)
```

The exact supplier falls short in a third to nearly half of the years, depending on the size of the stops. To fall short in one year in twenty, with 15-minute stops, it has to be **four times better** than what it signs.

Look at the middle column. With short stops, being twice as good already brings the risk down to 7%. With one-hour stops, it stays at 18%. Long, rare stops are harder to promise, because a single piece of bad luck uses up the whole year.

Andrés Gonzalez and Bjarne Helvik studied this oversight in telecommunication networks. The custom is to sign the long-run average, and that puts the contract at risk, because the availability measured over a period varies a great deal. They propose calculating the average and then applying a **safety factor**: promising a little less improves the chance of keeping the promise considerably [@gonzalez2009]. We read the abstract.

That gives back a good question for the Barra Alegre table. When Fausto says "I will put 99.999%", Mirela can ask: "in the last five years, in how many did you fall below what you signed?". Whoever answers "none" either has plenty of slack, or leaves a lot out of the count, or does not measure.

## Comparing two offers with different windows
The short part compared 99.99% per year with 99.9% per month by the time each allows. You can also compare them by the chance that the supplier will have to account for itself. Take one company that stops on average twice a year, for 15 minutes each time. In the long run it is available 99.994% of the time: better than any of the promises. In how many years does it break each contract at least once?

```python rodar
from math import exp


def goes_past(limit, stops, mean):
    """Chance that the stops add up to more than the limit."""
    x = limit / mean
    total, chance_n, inside, term = 0.0, exp(-stops), 0.0, exp(-x)
    for n in range(1, 60):
        chance_n *= stops / n
        inside += term
        term *= x / n
        total += chance_n * inside
    return total


per_year, mean = 2, 15
offers = (
    ("99.99% per year", 52.56, 1),
    ("99.99% per month", 4.32, 12),
    ("99.9% per month", 43.2, 12),
)
for name, allowed, times in offers:
    one = goes_past(allowed, per_year / times, mean)
    print(f"{name}: {1 - (1 - one) ** times:4.0%}")
```

The same company, with the same performance. Under the yearly four-nines contract, it has explaining to do in one year in five. Under the monthly four nines, in almost four years in five. Under the monthly **three** nines, in one in eight.

Read it as a buyer. The monthly 99.99% looks like the best shield, and it nearly always accuses a very good company: it becomes noise, or a high price. The monthly 99.9% leaves the good company in peace and still catches, in the same month, a 45-minute stop. Read it as a supplier. If someone asks for four nines per month, the honest answer is a price, a different design, or a no.

The good contract is not the most demanding one. It is the one that **separates** those who work well from those who work badly. The number of nines alone does not do that.

## How long without a stop proves four nines?
A new supplier says: "we have gone six months without a single stop; we are 99.99%". Six clean months are a good sign. Are they proof?

Turn the question round. If it were **worse** than 99.99%, what would be the chance of seeing six clean months anyway? Only when that chance is small, say 5%, do clean months convince.

::: teorema Failure-free time required
Suppose stops arrive at random, with mean length $d$, in a system with shortfall $u$. The mean number of stops in a time $T$ is $uT/d$. The chance of seeing none is $e^{-uT/d}$. For that chance to be at most 5%, you need
$$ T \ge \frac{d \,\ln 20}{u} \approx \frac{3d}{u}. $$
:::

::: demonstracao
Downtime over $T$ is, on average, $uT$. Divided by the mean length of each stop, it gives the mean number of stops, $uT/d$ (with $u$ small, the difference between total time and uptime does not matter). In a Poisson process, the chance of zero occurrences with mean $m$ is $e^{-m}$. Requiring $e^{-uT/d} \le 0.05$ means requiring $uT/d \ge \ln 20 \approx 3$.
:::

```python rodar
from math import log

for name, missing in (("99.9%", 1e-3), ("99.99%", 1e-4)):
    for minutes in (5, 15, 60):
        per_year = 525_600 * missing / minutes
        years = -log(0.05) / per_year
        print(f"{name}, stops of {minutes:2} min: {years:4.1f} years")
```

With typical stops of one hour, you need to go **3.4 years without a single one** to support 99.99% on the track record alone. For five nines, it would be 34. The market changes sooner. The system itself changes sooner: nobody goes three years without updating, and each update casts doubt on what the past showed.

```svg alt="Three bars: 0.3 years, 0.9 years and 3.4 years. A white mark shows six months" legenda="The white mark only gets past the first bar. For long stops, six clean months still prove little."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">years with no stop to support 99.99%</text><text x="20" y="56" font-size="15" fill="#e6edf3" text-anchor="start">5 min stops</text><rect x="20" y="64" width="23.4" height="24" rx="4" fill="#34d399"/><text x="74" y="82" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">0.3</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 76H43.4"/></circle><path d="M59 60V92" fill="none" stroke="#e6edf3" stroke-width="2.5"/><text x="20" y="108" font-size="15" fill="#e6edf3" text-anchor="start">15 min stops</text><rect x="20" y="116" width="70.2" height="24" rx="4" fill="#facc15"/><text x="100.2" y="134" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">0.9</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 128H90.2"/></circle><path d="M59 112V144" fill="none" stroke="#e6edf3" stroke-width="2.5"/><text x="20" y="160" font-size="15" fill="#e6edf3" text-anchor="start">1 hour stops</text><rect x="20" y="168" width="265.2" height="24" rx="4" fill="#fb8b8b"/><text x="295.2" y="186" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">3.4</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M20 180H285.2"/></circle><path d="M59 164V196" fill="none" stroke="#e6edf3" stroke-width="2.5"/><path d="M59.0 192V206" fill="none" stroke="#e6edf3" stroke-width="2.5"/><text x="67.0" y="212" font-size="15" fill="#e6edf3" text-anchor="start">six clean months reach here</text></svg>
```

This limit was discussed in earnest where failure kills. Littlewood and Strigini showed that, with no prior knowledge, after watching a time $t$ without failure, the chance of getting through another time $t$ without failure is only fifty-fifty [@littlewood1993, p. 7]. Ricky Butler and George Finelli, of NASA, did the sum for aircraft software and concluded that the levels required cannot be demonstrated by testing. The test would take longer than there is. And the shortcut of independent copies does not help, because proving the independence would take impossibly long as well: in one of their examples, more than a thousand years [@butler1993, p. 10].

The bus app is not an aeroplane. The lesson comes down in scale without losing its shape: **the more nines, the less experience can reach the promise.** Beyond a certain point, whoever promises is talking about the design, and not about the past. So ask for the design.

## A probe every five minutes cannot see four nines
Barra Alegre decided to measure from outside. A probe, a program that asks "are you there?", knocks on the app every five minutes. That makes 12 an hour, 8,640 in a 30-day month.

A single knock with no answer is worth 1 in 8,640, or 0.0116% of the month. The month drops to 99.988%. **One stumble by the probe brings down the four nines.** It may have been the council's own network. In the other direction, a four-minute stop fits entirely between two knocks and never shows.

| The probe knocks every | Knocks in 30 days | How many may fail at 99.99% | How many at 99.9% |
|---|---|---|---|
| 5 minutes | 8,640 | none | 8 |
| 1 minute | 43,200 | 4 | 43 |
| 10 seconds | 259,200 | 25 | 259 |

The rule of thumb: over the period, the probe needs to knock **many more times than the number you want to check**. To check 1 in 10,000, ten thousand knocks are the barest minimum.

Maurizio Naldi studied measuring clouds with network probes. Packets get lost on the way with the service in perfect health, and become false stops. The approach that worked best was to send a group of knocks and decide by majority [@naldi2017, p. 14]. And one detail of the study itself serves as a warning: the range he tested ran from 95% to 99.9% [@naldi2017, p. 15]. Four nines did not even enter.

Barra Alegre's choice, counting requests instead of minutes, helps here. With 300,000 requests a month, the ruler has 300,000 marks. The price is a different one: people who could not even open the app leave no mark at all.

## 99.9% for whom?
Suppose the app meets 99.9% of the requests in a month. Ten thousand people use it, thirty requests each. Three hundred answers went missing. Look at two cities with that same number:

- **City 1.** Three hundred people had one failure each. They tried again and got on with life.
- **City 2.** Ten people had all thirty failures. For them, the app did not work once that month.

The ten in the second city are not a random draw. They tend to have something in common: the same old phone model, the same neighbourhood with no signal, the screen reader that the last version broke. They are the ones who most need the service and who least show up in the count.

Tamás Hauer and colleagues found the industrial version of this in Google services. The count of successful requests leans towards heavy users, and the most active use the service a thousand times more than the least active. Besides, people who give up in the middle of a stop also stop generating failures, and the damage looks smaller. Their proposal is to measure the good time **of each person** and then combine it [@hauer2020, p. 545].

Barra Alegre does not need such a system to ask the right question. One more line in the report makes a start: "how many people went a whole day without a single answer?". If the reply is "the same ones as last month", the problem is not availability. It is access, and it has an address.

## "Available" has three mathematical meanings
Anyone who reads papers in the field meets three availabilities under the same name. It is worth knowing which one the sentence holds.

::: definicao Three availabilities
**At the instant** $t$: the chance that the service is up at that moment, $A(t)$.

**Over the interval**: the fraction of a period during which it was up. That is what a monthly report measures, and it is a drawn number: it changes from month to month.

**In the long run**: the value both head towards as time grows.
:::

::: exemplo The sum for a part that fails and gets repaired
Suppose failures at rate $\lambda$ and repairs at rate $\mu$, both constant. The chance of being up obeys $A'(t) = \mu(1 - A) - \lambda A$. Starting from $A(0) = 1$,
$$ A(t) = \frac{\mu}{\lambda + \mu} + \frac{\lambda}{\lambda + \mu}\, e^{-(\lambda + \mu)t}. $$
Check it: at $t = 0$ the sum is 1, and the derivative agrees. As $t$ grows, $\mu/(\lambda+\mu)$ is left. Since $\lambda = 1/\text{MTBF}$ and $\mu = 1/\text{MTTR}$, that is Gray's formula.
:::

With a mean repair of 15 minutes, the second term vanishes in about an hour. Availability **at the instant** settles quickly. Availability **over the interval** does not: the programs above showed that, after a whole year, it still swings around the average. Whoever uses Gray's formula to forecast next month is using the third definition to answer a question about the second.

## One long stop or many short ones? The answer changes sides
Fausto proposes: "would you prefer a whole morning down, or one hour a month?". The lesson [aula:sla] brings Axel Kieninger's thesis, in which the loss grows faster than time: lorries pile up at the gate, and one long stop costs far more than several short ones with the same total [@kieninger2015, p. 43-44]. It looks like the general rule. It is not.

Michael Sullivan, Josh Schellenberg and Marshall Blundell brought together surveys of electricity customers in the United States and estimated the cost of an interruption, by duration. In 2013 dollars [@sullivan2015, p. xii]:

| Who lost power | 1 hour | 16 hours | 16 times 1 hour (our sum) |
|---|---|---|---|
| Medium or large firm | 17,804 | 165,482 | 284,864 |
| Small firm | 647 | 9,055 | 10,352 |
| Home | 5.10 | 32.40 | 81.60 |

Here, sixteen short stops cost **more** than one long one. For the large firm, 72% more. The jolt of a momentary interruption alone costs 12,952 dollars, almost three quarters of a full hour. The machine trips, the batch is lost, the team waits for it to restart.

Both studies are right, in businesses of different shapes:

- **The loss lives in the restart.** Factory, video call, guided surgery. Prefer few stops, even if longer. Ask **how many times**.
- **The loss lives in the queue.** Loading dock, emergency department, bus stop. Prefer short stops. Ask **how long the worst one lasts**.

The Barra Alegre app belongs to the second family. Someone who checks at 7.00 and sees nothing tries again at 7.02. Two minutes pass. An hour makes them miss the hospital appointment. That is why her contract needs a number Fausto's offer did not bring: the longest a single stop may last.

# linhas
## Line 1: whoever leaves out the window has chosen the longest one
"99.99% available", and nothing more. When in doubt, which window should you assume? A prudent rule of ours: **read the worst interpretation the sentence allows.** If the supplier meant "per month", it would say so, because that is a stronger promise. The silence informs.

The same goes for what the sentence calls "available". The machine switched on? The home screen? The right bus time? A company may measure the front door with great care and leave wrong information behind it.

And it goes for **where** it was measured. "Platform availability" tends to be measured at the exit of the supplier's data centre. Between that exit and the phone of the person at the stop there is a mobile operator, an aerial, another company's map and a handset low on battery. None of them is in the number, and the person does not know that.

## Line 2: nine seconds a day is less than the time it takes to notice
Over a one-day window, 99.99% allows 8.64 seconds. Gray described, minute by minute, an ordinary stop in 1985: three minutes until someone decided a restart was needed, and ninety until everyone was back at work [@gray1985, p. 1]. Tools have improved a great deal. The question remains: how long does it take, in your team, between the error and someone **noticing**?

If the answer is "about five minutes", then no promise of four nines per day or per month can depend on people. It only fits if the system repairs itself. That is a quick honesty test for any offer:

- 99.9% per month, 43 minutes: a person who is awake and well trained can do it.
- 99.99% per month, 4.3 minutes: the person has barely reached the computer.
- 99.999% per month, 26 seconds: the phone is still ringing.

This reading is ours. It moves the conversation from "do you guarantee it?" to "what happens, on its own, in the first four minutes?".

## Line 3: the month has no fixed size
The short part used 30 days. In February, 99.99% allows 4.03 minutes. In a 31-day month, 4.46. The difference is small and has the makings of a quarrel, because a stop of 4 minutes and 15 seconds keeps the promise in March and breaks it in February.

Three choices settle it, and all of them work, as long as they are written down:

1. **Calendar month.** It matches the invoice. Its size varies.
2. **A rolling thirty days.** Every day is the end of a window. There is no "start of the month" at which to reset.
3. **Four weeks.** They always hold the same number of weekends, and this is the custom among those who follow [aula:slo].

Write down the time zone too. A stop from 11.50 pm to 12.10 am on the 31st belongs to two months, and the server's clock may be three hours ahead of the bus stop.

## Line 4: once the year is blown, nobody hurries
The long window has a second effect, and this one is human. Suppose 52 minutes a year, and a one-hour stop in February. The year's contract is lost. What does it demand from March to December? Nothing. One more stop, or ten, does not make the supplier's position any worse.

The mirror image happens as well. In November, with 50 minutes untouched, there is an urge to make that risky change "because there is still room".

Two pieces of research saw this behaviour up close, in other trades. Paul Oyer showed that sales in American manufacturing rise at the end of each company's **fiscal year** and fall at the start of the next. That is what you would expect of people paid on a yearly target who choose when to close an order [@oyer1998]. Pascal Courty and Gerald Marschke studied a large public training programme in which centres could choose when to record each person's result. They chose the date with an eye on the award. And the manoeuvre was not only on paper: it harmed the programme's true goal [@courty2004]. We read the abstracts.

The short window is no saint. Whoever blows the month on the 2nd has 28 days with nothing demanded. What changes is how long the amnesty lasts. Three remedies, from the lightest to the heaviest: a rolling window; steps of consequence, in which getting worse costs more; and a second limit that does not depend on the running total, such as the longest stop. The general study of targets that deform the work is in [aula:goodhart].

## Line 5: the stop has a beginning, and someone declares it
"A single stop, of 20 minutes." Who said it was 20? A stop has four possible beginnings: the first error, the first complaint, the first alarm and the moment someone opened the record. Between the first and the last another 20 minutes may fit.

The end has the same problem. The server was back at 7.20. The map updated at 7.31. The last person got in at 7.45.

Write the rule before the stop: **it begins at the first error an outside person would see and ends when the outside probe succeeds for five minutes in a row.** The five minutes are our choice, against flapping. Another team may choose another number. What does not work is deciding the next morning, with both sides staring at the contract.

## A glossary of sentences you will meet
Anyone who reads reports and company pages meets the nines in half a dozen moulds. The examples are invented. The middle column is what the sentence supports unaided.

| The sentence | What it actually says | What to ask |
|---|---|---|
| "Designed for 99.99%" | A design intention | What was it last year? |
| "SLA of 99.95%" | The point at which they return part of the price | How much do they return, and who has to ask? |
| "99.98% in 2025" | A measurement, with a one-year window | Measured where, and leaving out what? |
| "Infrastructure with five nines" | One part, and not the service | And end to end? |
| "Nearly 100% available" | Nothing that can be checked | How many minutes were missing? |
| "Zero critical incidents" | An internal classification | Who decides what is critical? |

The fourth row is the favourite trap of presentations. A five-nines part inside a service that depends on another, of two nines, delivers two nines. The best link does not pull the chain up.

There is rounding as well. A service at 99.96% appears as "100.0%" on a dashboard with one decimal place. That is 17 minutes in the month turned into perfection by a setting. **When the subject is nines, show the shortfall, and not the presence:** "17 minutes were missing" does not round to anything. How to use these numbers when talking about a company is in [aula:falarempresa] and [aula:empresapublica].

## Three numbers say what one hides
If the percentage adds the two questions together, separate them again. The Brazilian electricity sector has done so for decades, and per **consumer**. Maitê Nobre's dissertation, at the Federal University of Itajubá, describes the individual indicators [@nobre2017, p. 26]:

| Indicator | What it counts | In Barra Alegre's language |
|---|---|---|
| DIC | Total hours without power in the period | Downtime in the month |
| FIC | How many interruptions | How many times it stopped |
| DMIC | Length of the longest continuous interruption | The worst stop |

There are limits for different periods, by month, by quarter and by year. When the distributor goes past them, it owes compensation on the bill [@nobre2017, p. 31]. The dissertation dates from 2017, and the rule has changed since. We cite the idea, and not the values.

The idea answers both families of loss. FIC protects the factory, which suffers at the restart. DMIC protects whoever waits in the queue. The total, alone, protects nobody in particular. The same dissertation also brings a warning about money: comparing the compensation paid with the estimated cost to industry, the author concludes that the payment did not cover the loss and had not been reducing interruptions [@nobre2017, p. 78].

## Where the promise comes from, in an organisation with two hundred systems
A council has 14 digital systems. A large company has hundreds, and nobody negotiates hundreds of clauses. The temptation is to put the same number on all of them. The reverse route works better: start from what the organisation **does**, and not from what it has installed.

1. **List the capabilities someone expects to be up.** They are few. Telling people about the bus, booking an appointment, taking an emergency. The map is in [aula:mapacap].
2. **For each one, ask how long a person can hold out** before doing something else, and what that something else is. This is impact analysis, in [aula:bia].
3. **Turn the answer into a worst stop.** If the nurse rings nine hospitals in 25 minutes, a 20-minute stop is a nuisance, and a 3-hour one is another matter.
4. **Only then choose the percentage and the window**, which serve to add up the smaller stops.
5. **Go down to the systems.** Each inherits the demand of the most demanding capability it serves. Here comes the surprise: the address register, which nobody considered critical, holds up all three.

Step 5 tends to reveal debts between departments. The register team discovers that it has promised, without knowing, the availability of the emergency line. It is entitled to one of two things: a budget to deliver it, or a local copy of the addresses in the systems that cannot wait. Imposing the demand with neither is passing the risk along with an architecture stamp on it.

The way back is worth taking too. Systems that no urgent capability uses can **lose** nines. Removing weekend cover from where nobody needs it is one of the few availability decisions that give back money and rest at the same time.

## Five lines to reach the window without a quarrel
Mirela did not win the conversation by knowing more mathematics. She won it by asking in an order that let Fausto answer:

- "What do you tend to deliver, in an ordinary month?" It begins with what he is proud to tell.
- "And in the worst month of the last year?" It asks for the fact, with no adjective.
- "If that happened here, would the report say we had kept the promise?" It puts both on the same side of the sheet.
- "Which window would make the report tell the truth to the person at the stop?" He proposes, and does not only accept.
- "What do you need from us to deliver this?" A tight promise has a cost, and part of it is the council's: giving notice of route changes, granting access, replying the same day.

The last line is the one missing from almost every contract. Those who only make demands discover, at the first stop, that the supplier spent three days waiting for a file from the council itself. The sequence is ours, and not a research result.

## The day the two numbers do not match
The council measures from outside, the supplier from inside. In the third month, Fausto's report brings 99.93%, and Mirela's probe, 99.81%. One keeps the promise, the other does not. The reflex is to look for the liar. Nearly always both numbers are right and count different things. A script of ours, in this order:

1. **Compare the times, and not the percentages.** Put the lists of stops side by side, with start and end. The difference lives in two or three lines.
2. **Separate by cause.** A stop only the probe saw: the network in between, someone else's map, the probe itself. A stop only the supplier saw: a part of the service the probe does not test.
3. **Ask what the person saw.** If whoever was at the stop got no answer, the stop exists, even if the cause is someone else's. Who owns the repair is a separate question.
4. **Decide the rule for next time, in writing.** This month's may be a settlement. Next month's may not.

Two measurements that disagree are worth more than one that nobody discusses. The disagreement shows a stretch of the path that belonged to nobody. The full conversation about two numbers for the same question is in [aula:conflitonumero].

## Changing the yardstick without starting a war
Barra Alegre already had a yearly contract in force. Changing the window halfway looks like breaking an agreement, and that is how the other side will hear it. We propose a route in three steps:

- **Three months with both yardsticks.** The report brings the old count, which binds, and the new one, which only informs. Nobody is held to the second.
- **One meeting to look at the differences.** In which months did the two disagree? What did the new one see that the old one did not? Here the supplier tends to ask for fair adjustments, and it is the time to hear them.
- **The change, on the renewal date**, with a revised price. Whoever accepts a tighter promise takes on a cost, and pretending it does not exist spoils the relationship you wanted to repair.

The middle step also protects those who are asking. Sometimes it is the new yardstick that is wrong, and it is better to find out while it fines nobody.

## The whole clause, filled in
::: exemplo Availability of the timetable app, Barra Alegre
**What counts as served:** a timetable request that receives, within 3 seconds, the right forecast for that route.

**Promise:** 99.9% of the requests in the calendar month, in local time.

**Worst stop:** none above 30 minutes, at any time of day.

**How many times:** up to 4 stops a month longer than 2 minutes.

**Maintenance:** inside the count. Three days' notice, between 1 am and 5 am.

**Who measures:** the council's probe, every 30 seconds, from two different places, plus the app's log of requests. If they disagree, the worse one stands until the cause is explained.

**Beginning and end:** from the first error seen from outside to five minutes of successes in a row.

**When it is not kept:** a report within five working days, with the time of each fact. Discount set out in the annex.

**Review:** every six months, or when the app starts selling tickets.
:::

The values are invented. The clause is a model for a conversation, and anyone signing a public contract needs a legal opinion. Notice that there are three promises instead of one, and that none of them has four nines. It is **more demanding** than Fausto's original offer.

# quebre
## The same storm, seen in one hour, in twelve and in eleven days
Arguing about the window looks like a laboratory quarrel. In 2026 it reached the Tribunal de Contas da União (TCU), Brazil's federal audit court.

Electricity distributors have a yearly limit for the hours each consumer goes without power, on average. Some interruptions may leave the count. One of them is the emergency situation: an outside event so severe that it prevents an immediate response [@tcu2026, p. 5-6]. A distributor in Rio de Janeiro, with its concession up for renewal, stayed a little below the limit from 2021 to 2024. Over the same period, what left the count grew a great deal. The full table is in [aula:bomkpi]. Two years matter here, translated by us into a percentage of the year with power:

| Year | With the exclusions, official number | Adding back what was excluded |
|---|---|---|
| 2023 | 9.00 h: 99.90% | 30.42 h: 99.65% |
| 2024 | 9.13 h: 99.90% | 25.81 h: 99.71% |

The difference looks small as a percentage, and it is 21 hours in one year and 17 in the other [@tcu2026, p. 10]. It is a good reminder of how the scale of nines erases people.

Now, the window. To take a storm out of the count, the rule requires the damage to pass a certain size. **Damage measured over how long?** The distributor treated periods of 2 to 11 days as a single event, and added up everything that went down in them. The regulator looked hour by hour, and saw long stretches in which the severity was low or nil. The company replied that the formula had been designed for 12 hours, and that the hourly test was twelve times stricter than the rule. The regulator accepted part of the argument, moved to a rolling 12-hour window, and kept its conclusion that most of the events did not justify the whole exclusion [@tcu2026, p. 8-9].

```svg alt="Bars of damage through a storm with two peaks; below, a short window on the peak, a twelve-hour one that moves and one that covers everything" legenda="The bars are invented. The wider the window, the more calm hours leave the count along with the peak."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="20" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">one storm, three windows</text><rect x="20" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="35" y="109" width="11" height="3" rx="2" fill="#c084fc"/><rect x="50" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="65" y="82" width="11" height="30" rx="2" fill="#c084fc"/><rect x="80" y="50" width="11" height="62" rx="2" fill="#c084fc"/><rect x="95" y="42" width="11" height="70" rx="2" fill="#c084fc"/><rect x="110" y="72" width="11" height="40" rx="2" fill="#c084fc"/><rect x="125" y="100" width="11" height="12" rx="2" fill="#c084fc"/><rect x="140" y="107" width="11" height="5" rx="2" fill="#c084fc"/><rect x="155" y="109" width="11" height="3" rx="2" fill="#c084fc"/><rect x="170" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="185" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="200" y="108" width="11" height="4" rx="2" fill="#c084fc"/><rect x="215" y="104" width="11" height="8" rx="2" fill="#c084fc"/><rect x="230" y="86" width="11" height="26" rx="2" fill="#c084fc"/><rect x="245" y="78" width="11" height="34" rx="2" fill="#c084fc"/><rect x="260" y="94" width="11" height="18" rx="2" fill="#c084fc"/><rect x="275" y="106" width="11" height="6" rx="2" fill="#c084fc"/><rect x="290" y="109" width="11" height="3" rx="2" fill="#c084fc"/><rect x="305" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="320" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="335" y="109" width="11" height="3" rx="2" fill="#c084fc"/><rect x="350" y="110" width="11" height="2" rx="2" fill="#c084fc"/><rect x="365" y="110" width="11" height="2" rx="2" fill="#c084fc"/><path d="M20 113H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="62" y="126" width="60" height="9" rx="4" fill="#6aaeff"/><text x="20" y="153" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">hour by hour: only peaks count</text><rect x="50" y="166" width="110" height="9" rx="4" fill="#facc15"/><text x="20" y="193" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">a rolling 12 hours</text><rect x="20" y="206" width="360" height="9" rx="4" fill="#fb8b8b"/><text x="20" y="233" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2 to 11 days as one: all goes out</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M50 170.5H270"/></circle></svg>
```

On 22 April 2026, the court ruled on the case. It upheld the complaint and put the regulator on notice for its delay in inspecting. On the question everyone wanted answered, it wrote that there are consistent signs of improper use, **and** that there is no settled technical basis for stating that there was manipulation [@tcuacordao, p. 23, 25]. One of the reasons is the dispute over method itself. Nobody had written down, beforehand, over how long a storm is measured.

::: limite What is not known
We read the technical opinion and the reporting judge's vote with the ruling, in the copies published by an industry news site. The company contests the method. The case went on after April, in other proceedings, and we did not open any official document from those stages. Check the situation before citing it. The rise in exclusions also coincides with more severe weather events, and the opinion acknowledges this [@tcu2026, p. 11].
:::

The lesson for Barra Alegre costs one line of contract. Every exclusion needs its **own window**: up to how many hours, counted in what way, proved by whom. Whoever writes "except force majeure" and stops there has left the most expensive part for later.

## When nobody is using it, the clock says it is perfect
Go back to the real S3 contract. The monthly count is the average of five-minute intervals. And there is a sentence hardly anyone comments on: if you made no request in an interval, it enters with **zero error** [@awss3sla]. Silence counts as success.

For a system that works day and night, nothing changes. For one that only works office hours, a great deal does. Suppose requests only on 22 working days, 8 hours a day. That makes 2,112 intervals with use, inside 8,640 in the month. The service fails completely during one working hour: 12 intervals.

- By the monthly rule: $1 - 12/8640 = 99.86\%$.
- By the intervals in which you needed it: $1 - 12/2112 = 99.43\%$.

The same contract, the same hour. The night and the Sunday, when nobody asked for anything, diluted your Tuesday by four. There is no bad faith: the rule is published, and the supplier has no way of knowing what you would have asked for. You do. **Redo the sum with your own hours of use before comparing offers.**

## One number for the whole city
Otília runs the Management Department of Barra Alegre. On Friday she presents to the mayor's office the city's new dashboard, with one large square: "Availability of digital services: 99.99%". There are 14 systems, and a single contract, with Fausto's company. The standard is hers: 99.99% **per year**, the same for all, with a 12% volume discount.

On Tuesday, Mirela's clause arrives: monthly, by requests, with a worst stop. If it is accepted, the large square no longer adds up. Dalva answers for the council's architecture. Otília asks her to "confirm the standard". Mirela asks her to "stand up for whoever is at the bus stop". Each sends the message with the other in copy.

### What is at stake for each person
**Otília** does not want to hide anything. Before her there were 14 contracts, 14 yardsticks and no answer when the mayor's office asked "is it working?". The single number was her achievement. An exception for one opens the door to thirteen.

**Mirela** has already had to explain a 20-minute morning with a contract that said all was well. She does not want to repeat it. She also rather enjoyed being right.

**Fausto** knows he can meet the bus clause. He could not for all 14. If it becomes the general rule, he would rather lose the contract. He has told nobody, because nobody asked.

**Ivete** runs the overnight shift at Fausto's company. Every version of the agreement pushes maintenance to "between 1 am and 5 am". There are four of them. She learned of the change from the calendar.

::: exercicio Before reading on
Dalva has ten minutes with the two of them. Which question does she ask first? Which rule does she propose, and who loses by it? Write it down and keep it.
:::

### What Dalva did
She brought a sum instead of a position. If 13 systems are perfect in a month and one is down for ten hours, the mean of the 14 is 99.90%. The large square barely flickers. "This dashboard was made so that the mayor's office would know when something goes wrong. Can it?"

```svg alt="Two dashboards for the same month. On the left, a mean of 99.90%, which looks fine. On the right, fourteen dots, one red: health, down ten hours" legenda="The month is the same. The mean dilutes the stopped service in the thirteen that worked; the count gives it a name."
<svg viewBox="0 0 400 206" font-family="system-ui"><rect width="400" height="206" fill="#0f1419"/><text x="102" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">mean of the 14</text><text x="298" y="26" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">the count</text><rect x="12" y="40" width="180" height="150" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102" y="112" font-size="30" fill="#34d399" text-anchor="middle" font-weight="700">99.90%</text><text x="102" y="146" font-size="15" fill="#e6edf3" text-anchor="middle">looks fine</text><rect x="208" y="40" width="180" height="150" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><circle cx="234" cy="66" r="8" fill="#34d399"/><circle cx="256" cy="66" r="8" fill="#34d399"/><circle cx="278" cy="66" r="8" fill="#34d399"/><circle cx="300" cy="66" r="8" fill="#34d399"/><circle cx="322" cy="66" r="8" fill="#34d399"/><circle cx="344" cy="66" r="8" fill="#34d399"/><circle cx="366" cy="66" r="8" fill="#34d399"/><circle cx="234" cy="92" r="8" fill="#34d399"/><circle cx="256" cy="92" r="8" fill="#34d399"/><circle cx="278" cy="92" r="8" fill="#fb8b8b"/><circle cx="300" cy="92" r="8" fill="#34d399"/><circle cx="322" cy="92" r="8" fill="#34d399"/><circle cx="344" cy="92" r="8" fill="#34d399"/><circle cx="366" cy="92" r="8" fill="#34d399"/><text x="298" y="134" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">13 of 14 kept it</text><text x="298" y="158" font-size="15" fill="#fb8b8b" text-anchor="middle">missed: health,</text><text x="298" y="177" font-size="15" fill="#fb8b8b" text-anchor="middle">down 10 hours</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M234 79H366"/></circle></svg>
```

Then she proposed two classes, with the whole sentence written in each:

| Class | What for | Promise | Systems |
|---|---|---|---|
| Street | Someone is standing there, waiting | Per month, by requests, with a worst stop of 30 minutes | Bus, health, emergency |
| Counter | The request can wait until the next day | Per quarter, in office-hours minutes | The other 11 |

And the dashboard swapped the mean for a count: "13 of the 14 services kept their own promise this month. Missed: health bookings, down 10 hours on Tuesday".

The price showed at once. The discount fell from 12% to 8%. Otília lost the four-nines square and gained one that sometimes turns amber, in front of the mayor's office. Mirela had to hand over her clause as a model for the health team, who changed it. And the three teams in the Street class now had a visible bad month, which nobody had held them to before.

The ways out she turned down were reasonable. Keeping the yearly standard preserves the discount and the comparison, and serves well a city in which nothing stops people in the street. Letting each department write its own rule respects those who know the service, and returns Otília to 14 contracts with no answer.

### Why the yardstick becomes territory
Research on targets helps to read the scene without hunting for culprits. Oyer, and Courty and Marschke, found ordinary people arranging time around the window they were given [@oyer1998; @courty2004]. Whoever defines the window defines when others can relax. Otília was defending more than a number. She was defending the right to say, in everyone's name, when all is well.

The electricity case shows the other face. The indicator was calculated and declared by the party who would be judged by it, and inspection reached few [@tcu2026, p. 11-12]. There, as at the council, the question for whoever looks after architecture is not "who is right?". It is: **who measures, who gains from the result, and are they the same person?**

### Whom nobody invited
"Between 1 am and 5 am" looks like the technical, ownerless part of the agreement. It has owners: Ivete and three more people. In Brazil, the law treats night work as heavier. From 10 pm to 5 am, in towns, the hour of a formally employed worker counts as 52 minutes and 30 seconds, with at least 20% extra pay [@clt, art. 73]. A review of dozens of meta-analyses links shift work to insufficient sleep and to more accidents [@kecklund2016].

And there is the technical irony. Maintenance is one of the most common causes of downtime [@meza2018, p. 6]. The agreement asks for it to be done at the hour when people are most tired, in the name of availability. Sometimes that is right: at 3 am, 20 people use the app, and at 7 am, 3,000. But it is a trade, and those who pay for it were not at the table. Dalva only noticed on Wednesday, when Ivete wrote asking whether anyone had counted the days off. The clause gained a line: at most two overnight sessions a month, with the team told on the same date as the public.

::: solucao A possible answer for the ten minutes
"Before the rule, one question for both of you: when this number is bad, who needs to do what, and how soon?" If Otília's answer is "ring Fausto the same day", the one-year window does not even serve her.

**From 0 to 5.** Recognises what each one protects (1). Shows with a number what the mean hides (1). Proposes a rule that fits all 14, and not a favour to Mirela (1). Says who loses, including the discount (1). Remembers who will be working overnight (1).
:::

**One step up.** A principal does not choose between Otília's yardstick and Mirela's: they ask which decision each yardstick feeds, and write both with the window in plain view. They also accept the awkward part of neutrality, which is asking of Mirela the same as they asked of Otília. For whoever is in charge, the dashboard speaks of their own request. The mayor's office wanted "one number only" and rewarded the person who brought it. Nobody asked what the number would stop showing. A director who wants to know when something goes wrong can ask for something else: the short list of what failed, with the time, and the name of whoever is already on it.

## Paying for more copies pays off until it stops paying off
Carlos Mágno, in a dissertation at the Federal University of Pernambuco, modelled a cloud video surveillance service for a small company. He compared 18 arrangements of equipment [@magno2015, p. 86-89]. Three of them tell the story:

| Arrangement | Cost | Availability in the model | Downtime per year (our sum) |
|---|---|---|---|
| No copies | R\$ 33,115.80 | 99.27% | 63.9 h |
| Two of each machine and one spare camera | R\$ 47,624.35 | 99.884% | 10.2 h |
| Three of each machine and two spare cameras | R\$ 62,132.90 | 99.885% | 10.1 h |

The first 14,500 reais remove almost 54 hours of downtime a year. The next 14,500 remove **five minutes**. What is left down comes from the parts nobody duplicated, such as the network link. It is the same effect as the common cause, seen from the side of the bill.

It is a model, with prices of its time, and not a measurement in production. If a supplier offers a third copy of something, ask **what the bottleneck is now**.

## Up to which nine is it worth climbing?
Mágno's model suggests a rule anyone can apply. The next nine gives back nine tenths of the time still missing. Buy it if that time, to those who use the service, is worth more than it costs.

In Barra Alegre, with invented numbers: the app is at 99% per month, 432 minutes down. Each minute, averaged over the day, leaves 7 requests unanswered. The city puts £2 on each lost request, between calls to the helpline and people arriving late.

| Climb from | Gives back per month | Worth to the city | Price ceiling |
|---|---|---|---|
| 99% to 99.9% | 389 minutes | 2,723 requests | £5,400 |
| 99.9% to 99.99% | 39 minutes | 272 requests | £540 |
| 99.99% to 99.999% | 3.9 minutes | 27 requests | £54 |

£54 a month does not even buy the time to discuss the matter. The sum is ready for a decision: **the third nine pays for itself, the fourth does not**.

Distrust the table in two places before using it. The £2 is the most fragile part, and it carries a political choice: how much is the delay of someone who depends on the bus worth? A mean also hides the worst case. If losing a hospital appointment does not fit into £2, the worst stop needs a limit of its own, which the sum in the middle will never ask for.

## People are a source of nines too
So far, people have appeared as a cause of failure. That is half the story. Richard Kuhn studied failures in the American public telephone network and concluded that one of the keys to its reliability was precisely **human intervention**: the parts of the network were loosely tied to one another, and that gave someone time to act before the problem spread [@kuhn1997]. We read the abstract.

Gray, who attributed 42% of stops to administration, made a point of turning the number round. There were 41 critical mistakes in more than 1,300 combined years of operation. He marvels at how careful those people were [@gray1985, p. 3-4].

The two messages fit together. Whoever counts human failures without counting human repairs concludes that the solution is to remove people. Whoever designs the service may conclude something else: give people parts that switch off separately, time to think and the right to sleep. Preparing for the hour of the stop is in [aula:incidente].

## When the question about the window gets in the way
**When the harm does not fit into minutes.** If the service returns the wrong balance for ten seconds, availability is excellent and the problem is very serious. Nines measure presence, and not correctness. The same goes for a data leak.

**When the question becomes a duel.** "But over which window?", said with a smile in front of the other person's customer, ends the conversation. The version that works brings the sum already done: "if that is per month, it comes to 4 minutes; is that right?".

**When the service is small.** With 40 requests a month, a single failure is 2.5%. No percentage with nines makes sense. Count failures: "at most one per quarter".

**When lives are at stake.** Emergency centres and medical equipment follow rules of their own, and the conversation starts with what happens **during** the stop: the paper, the telephone, the plan. No percentage replaces that. The route is in [aula:bia].

# agora
## On Monday: twenty minutes with a number you already use
Find a number with nines in one of your team's documents: a contract, a dashboard, a presentation.

1. **Write down the window.** If you do not find it in five minutes, write "not stated".
2. **Convert it to time**, in the window it states and in the month.
3. **Mark the type:** design, contract, target or measurement.
4. **Look for the exclusions** and add up the most they allow.
5. **Send one question** to whoever looks after the number: "what was the worst stop of the last year, and how long did it last?".

The fifth tends to teach more than the other four.

## Exercises
::: exercicio 1. Three and a half nines
An offer says "99.95%". (a) How much may be missing in a 30-day month, a 90-day quarter and a year? (b) How many nines is that, by the formula? (c) In which windows does a 50-minute stop keep the promise?
:::

::: solucao
(a) 0.05% of 43,200 is 21.6 minutes. Of 129,600, 64.8. Of 525,600, 262.8, or 4 hours and 23 minutes.

(b) $-\log_{10} 0.0005 \approx 3.3$. The "and a half" of conversation is generous: three and a half nines by the formula would be 99.968%.

(c) In the quarter and the year. In the month, no.
:::

::: exercicio 2. Half the failures or half the repair
A service stops on average once every 30 days and takes 60 minutes to come back. (a) What is its availability? (b) Which yields more: failing half as often or coming back in half the time? (c) Then why does the choice matter?
:::

::: solucao
(a) Thirty days are 43,200 minutes. $A = 43200/(43200+60) = 99.861\%$.

(b) A tie. With twice the interval: $86400/86460 = 99.931\%$. With half the repair: $43200/43230 = 99.931\%$. The two sums are the same fraction: $86400/86460 = 43200/43230$.

(c) Because the two options change different lives. Failing less pleases those who suffer at the restart. Coming back sooner pleases those in the queue. And the price tends to differ: coming back sooner can be trained, and failing less often demands that you stop changing things.
:::

::: exercicio 3. Proving the change of window
A service keeps the promise $A$ in every month of the year. Show that it keeps $A$ over the year. Then give an example showing that the converse is false, and say how many months, at most, can break it while the year keeps it.
:::

::: solucao
Let $u = 1 - A$, $J_i$ the length of month $i$ and $P_i$ its downtime. Keeping every month means $P_i \le u J_i$ for all $i$. Adding up, $\sum P_i \le u \sum J_i$, which is keeping the year.

The converse is false: at 99.99%, twenty minutes in January and nothing afterwards keep the year and break January.

How many can break it? Up to **eleven**, in months of equal length. Each can pass the limit $uJ$ by a sliver $e$, provided the twelfth makes up for it: $11(uJ + e) \le 12uJ$ requires $e \le uJ/11$. Twelve cannot, because the sum would go past. So "it kept the year" is compatible with eleven months of broken promise.
:::

::: exercicio 4. Convince with the track record
A supplier went 14 months without a stop. Typical stops in the trade last 30 minutes. (a) What level of availability does that record support, at the 5% criterion? (b) What else would you ask for?
:::

::: solucao
(a) $u = d \ln 20 / T$. Fourteen months are about 613,200 minutes. $u = 30 \times 3.0 / 613200 \approx 0.00015$. It supports 99.985%. Almost four nines, and not four.

(b) The record of changes: a system that has not changed in 14 months may stop at the first update. The definition of stop they used. And customers like you, because 14 months of a lightly used service say little about your peak.
:::

::: exercicio 5. The second copy
A database is down 0.5% of the time. The team proposes a standby copy, with the same software, in the same building. An estimated 20% of stops have a cause common to both. (a) What is the availability of the pair? (b) What if common causes fell to 2%, with the copy in another building and updated on another day? (c) Which yields more: the second measure or a third copy in the same building?
:::

::: solucao
(a) $u = 0.2 \times 0.005 + (0.8 \times 0.005)^2 = 0.001 + 0.000016 = 0.001016$. That is 99.90%, or 8.9 hours a year. Alone, it was 43.8 hours.

(b) $u = 0.02 \times 0.005 + (0.98 \times 0.005)^2 = 0.0001 + 0.000024 = 0.000124$. That is 99.988%, or 1.1 hours a year.

(c) The second measure, by far. The third copy in the same building only touches the small part, of 0.000016. The 0.001 stays where it is. **Separating is worth more than multiplying.**
:::

::: exercicio 6. Twenty seconds with whoever decides
In up to 20 seconds, out loud, explain to someone outside the field why "99.99% per year" can be worse than "99.9% per month".
:::

::: solucao
An example: "Both allow about the same time down in one go, some 45 or 50 minutes. With the monthly one, if it goes past that, we know and we act within thirty days. With the yearly one, it can happen in March, and only in December does anyone do the sum."

**From 0 to 3.** Uses minutes, and not a percentage (1). Says when you find out (1). Does not call anyone a cheat (1).
:::

## A qualification case: the Vila Rosa bed centre
The Vila Rosa health consortium, fictional, is choosing the system that shows free beds to 9 hospitals, day and night. Three offers, with last year's record:

| | Offer A | Offer B | Offer C |
|---|---|---|---|
| Promise | 99.99% per year | 99.9% per month | 99.95% per quarter |
| Exclusions | Scheduled maintenance | None | Minutes with less than 5% errors |
| Stops in the year | One, of 48 min | 22, adding up to 264 min; worst month, 38 min; longest, 26 min | Two, of 50 min, in different quarters |
| Other facts | 6 maintenance sessions of 3 h, at night | All at varied times | Three weeks with 4% of requests failing |
| Price per year | £310,000 | £340,000 | £290,000 |

Who uses it: the nurse looking for a bed in the small hours. If the system stops, she rings the 9 hospitals, one by one, for about 25 minutes.

Write the recommendation on one page. Say whether each offer kept its own promise, how much was really missing, what you would ask of each and what would make the opinion change.

::: solucao Comments and marking
**All three kept it.** A: 48 minutes fit into 52.6. B: the worst month, 38, fits into 43.2. C: 50 fits into 64.8, and the 4% does not count. Three kept promises do not help you choose.

**What was really missing.** A: $48 + 6 \times 180 = 1{,}128$ minutes, or 99.79%. B: 264 minutes, 99.95%. C: 100 minutes by the clock, 99.98%. Counting requests, with similar use all year, the three weeks add $0.04 \times 21/365 = 0.23\%$. With the stops, 99.75%.

**Shape.** For the nurse, what hurts is the queue of phone calls. Three-hour stops at night, like A's, are the worst: the small hours are emergency time. B's last 12 minutes on average, less than the 25 of phone calls. C's 4% is treacherous: she does not know whether the bed has gone or the request failed.

**Reading 1.** B, despite the price: no exclusions, with a visible bad month and stops shorter than the manual plan. Ask for a 30-minute ceiling and a cut in the 22.

**Reading 2.** C, if it agrees to drop the 5% limit and count requests. It is the cheapest and stops the least. The risk is finding out that it does not agree after signing.

**Hard to defend:** A, without breaking the maintenance into parts. And any choice made on the number of nines.

**From 0 to 10.** Checks the three promises (1). Redoes the real shortfall, with exclusions (3). Deals with the 4% (2). Links the shape of the stop to the nurse (2). Asks something concrete of each offer (1). Says what would change the opinion (1).
:::

## A research project that fits in one semester
**Question.** Do people who approve contracts choose better when availability comes as time, instead of a percentage?

**Method.** An experiment with about 200 professionals, drawn at random into three groups. All choose between the same pairs of offers: one group sees percentages, another sees minutes per month, the third sees minutes and the worst stop. Record the choice, the price they agree to pay and their confidence. Publish the plan before collecting.

**Threats to validity.** Choosing on a screen is not signing a contract. Those who agree to take part may be those who like numbers. "Better" needs a prior definition: for example, the offer with the smaller loss in a written scenario.

**Why it is worth it.** The time-saving bias was measured on the road and in the clinic [@svenson2008; @eriksson2013, p. 492]. We did not find in this search a test with nines.

# lembrar
## What is firm, what is likely and what is ours
**Firm.** Converting percentage into time, the division by ten at each nine, the swap of a nine between month and year, the sum of failure-free time: these are arithmetic and probability, with the assumptions in view. Whoever has exactly the average they promise falls short in a good share of years.

**Well supported.** Failures arrive in bursts and bring down sums that assume independence. Maintenance and operation appear among the most common causes. The cost of a stop is not proportional to its length, and the direction depends on the business. The studies come from a few large companies.

**Ours.** The rule of reading the worst interpretation, the four-minute test, the Barra Alegre clause, Dalva's two classes.

**How far we read.** Of the 24 works in this lesson, 6 were read only as abstracts: those on sales, training, shift work, telephony, time saving in the clinic and telecommunication contracts. Of the others, we read the parts listed in each note.

## The debate: is a percentage worth having?
**Against.** Mogul and Wilkes argue that nines are not enough, and that it is hard to say what "up" means to the user [@mogul2019, p. 1-2]. Hauer and colleagues show that the monthly average paints a rosier picture than reality, and propose looking at all windows at once [@hauer2020, p. 550-551]. Littlewood and Strigini recall that there are levels nobody can demonstrate [@littlewood1993, p. 7].

**In favour.** A common number allows comparing, contracting and holding to account. Without it, the "best effort" the short part turned down comes back. And the alternatives ask for data a small city does not have.

Our position lies in the middle, and can be challenged. Use the percentage to agree. Never use it alone to understand. Beside it, always, the window, the worst stop and one person who was waiting.

## Open questions and how to investigate each
**How much do those who measure themselves promise?** The electricity case suggests that the weak point lies in the exclusions. *How to investigate:* compare, in one group of public digital services, the declared number with that of an independent probe, for a year. *Threat:* the probe errs too, and measures from one place only. *What would change the conclusion:* small differences with no direction.

**Does a rolling window truly change the work?** The sum says it shortens the amnesty. The studies of sales and training suggest that people rearrange time around the rule [@oyer1998; @courty2004]. *How to investigate:* follow teams before and after the change, looking at when they make risky changes. *Threat:* those who change the window tend to change other things.

**How much of the common cause can be seen beforehand?** Ford and colleagues measured bursts in one company's machines [@ford2010, p. 5]. Whoever buys from three suppliers does not know what they share underneath. *How to investigate:* map declared dependencies and compare them with public simultaneous stops. *Threat:* you only see what becomes news.

## What would make this lesson change its advice
- An experiment in which showing minutes made choices worse.
- Evidence that the monthly window increases night shifts without improving life for users.
- A public, mandatory availability standard, with fixed window and exclusions, which would make the question unnecessary.

## Sentences to take away
- **"Over which window?"**
- **"How much is that in minutes?"**
- **"How many times, and how long was the worst?"**
- **"What was left out, and who decides it was?"**
- **"What do the copies have in common?"**
- **"Who will be awake for this?"**
