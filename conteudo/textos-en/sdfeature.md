# ideia
## A feature is an answer with a time stamped on it
"Bikes at the station" looks like a number. For a system, almost everything is missing: at which station, at what moment, seen by whom and when. The definition below settles those questions at once, and the rest of the lesson follows from it.

::: definicao A feature, with its clocks
A **feature** is a function $f(k, t)$ that returns a value for a key $k$, such as station 214, at a moment $t$. Each stored value carries two times: $o$, when the fact **happened**, and $c$, when the value **arrived** somewhere the model can read it. A forecast made at $t$ may only use values with $o \le t$ **and** $c \le t$.
:::

The second "and" is what separates an honest training set from one that promises too much. We will come back to it with a program.

A **feature platform** is the system that stores those functions, computes the values, hands today's value to whoever forecasts and yesterday's to whoever trains. The mechanism is in [aula:fstore] and [aula:pit]. Here the question is the one a panel asks: *do you need one, at what pace, and what will go wrong?*

## Four promises, and each author insists on one
The word covers different things depending on who is speaking. Reading three definitions side by side avoids an argument in which everyone is right.

Laurel Orr and colleagues, some of whom built the first industrial platform in 2017, speak of standardising and managing features and workflows, with less effort for the teams [@orr2021, p. 1]. The promise is **reuse**. Javier de la Rúa Martínez and colleagues, who maintain an open platform, put consistency between the stages of computing, training and forecasting at the centre [@martinez2024, p. 1-3]. The promise is **the same sum on both sides**. Eric Breck and colleagues, at Google, start from the data: watch what comes in, because a mistake there cancels the gains of any model [@breck2019, p. 1]. The promise is **checking**. The fourth, **freshness**, is the one the customer asks for out loud.

| Promise | What it prevents | What it costs to keep | Who notices its absence |
|---|---|---|---|
| Freshness | deciding with an old number | processing and being on call | whoever uses the forecast |
| Same sum on both sides | a model that is good in the test and bad on the street | a single definition, in a single place | nobody, for weeks |
| Correct history in time | training with the future | two times on every row | nobody, until launch |
| Reuse | ten versions of "active customer" | a catalogue, an owner, a contract | the second team |

The second row costs the most and shows the least. Xuanhe Zhou and colleagues cite the case of a digital bank in which "account balance" meant the balance at that instant for those who built the app and the previous day's balance for those who trained the model. They report that, in their experience, checking whether the two sides say the same thing can take months, and even a year [@zhou2025, p. 2]. It is an account by people who make the solution. The balance example needs no trust in them: two teams, one name, two sums, and no program that complains.

A platform can keep one promise and fail the others. In an interview, when you hear "we need a feature store", ask which of the four hurts. The answers call for different purchases.

Reuse has a number that travels. Martínez and colleagues quote a report from Facebook: most features used by many models, and the hundred most popular in more than a hundred models each [@martinez2024, p. 1]. That is a company with thousands of models. Pedala has one. The reuse argument does not apply, and telling the panel so is worth more than quoting the number.

## The oldest relative is the materialised view
None of this was born with machine learning. For decades, databases have stored the result of a query so as not to compute it again, and that is called a **materialised view**. When the source data changes, the copy goes stale, and someone has to decide when to rebuild it. Martin Kleppmann explains the trade in terms that work here unchanged: reads become faster, and each write becomes dearer [@kleppmann2017, p. 101].

What machine learning added was the need to **travel in time**. A report wants the value now. A training set wants the value that was visible at 8.20 on a Tuesday in March. That need, and not volume, is what makes the platform different from a cache.

::: debate A new category, or a database under another name?
**For a new category.** General-purpose databases do not handle the join that respects time well, and queries written by hand tend to be complex and wrong [@martinez2024, p. 5]. Measurements of specialised systems show large gains over long windows [@zhou2025, p. 1].

**Against.** Both texts come from people who sell or maintain platforms. For a few features and one model, a table with two time columns and a well-tested query keep all four promises.

**What decides.** The number of *independent readers*. With one model, the definition lives in its code. With five models from three teams, it has to live somewhere with an owner. Volume is almost never the reason. This is the reading of the lesson, and the section "Break it on purpose" brings the counterexample.
:::

## What belongs to the neighbouring lessons
- The case with three AI systems, and the order between them, is in [aula:sdia]. Search with generation is in [aula:sdrag].
- The interview clock is in [aula:metodosd]; the opening questions are in [aula:abrircaso].
- Choosing between batch, on demand and stream for the **model** is in [aula:serving]. Here the choice is for the **feature**.
- The record with two times for a bank balance is in [aula:saldoreal]. A case with decisions in thousandths of a second is in [aula:sdantifraude].

# imagine
## The scoreboard is right about silence and wrong about the crowd
The old scoreboard does not flash. That is the heart of the lesson: a late value looks the same as a right one, and the reader has no way to suspect it.

The image misleads in three places. In the stadium the match is in plain sight, and anyone corrects the scoreboard by looking. The model sees only the scoreboard. In football the number changes a few times; at a station, every minute. And the scoreboard does not influence the match. Iolanda's forecast does: it sends the lorry, the lorry fills the station, and the next number is already a result of the previous forecast.

Keep the third point. It returns as the failure that is hardest to see.

# preveja
## "Fresher is always better"
In December 2026, Lu Yi and colleagues published a test that separates two things that usually go together. They compared rules for choosing which refresh task runs first when machines are short. Their rule cut the accumulated delay by 54.6% against the alternative. The error of the **forecast** stayed practically the same: 1.45% above the ideal with the new rule and 1.43% with the old one [@yi2026, p. 1]. The authors conclude that the gain in freshness, on its own, does not say what a minute of delay costs in the application [@yi2026, p. 5].

It is a small experiment, with one series of house sales and artificial bursts, and no peer review that we know of. It works as a counterexample, and one counterexample brings down an "always".

There is a reason for it. Chaokun Chang, Eric Lo and Chunxiao Ye exploit the fact that many models tolerate approximate inputs: by computing features from part of the data, they sped up forecasts by between 5.3 and 16.6 times, with almost no loss of accuracy [@chang2024, p. 1]. The model looks at dozens of values, and one of them being slightly off rarely changes the decision.

**The opposite happens too.** Sarah Wooders and colleagues show a case in which the forecast error closely follows the time since the last refresh [@wooders2023, p. 2]. The three studies live together without a quarrel. The question "how much is freshness worth?" has no general answer. It has the answer of your model, measured.

## "The new model beats the history"
Sorath Asnani, in a dissertation at the Politecnico di Torino, compared three models with a modest alternative for forecasting bikes at 268 stations, with data from 2008. The alternative was the historic mean. The average error, in bikes [@asnani2018, p. 33-37]:

| Lead time | Historic mean | Best model | Random forest |
|---|---|---|---|
| 10 minutes | 1.19 | 1.23 | 1.90 |
| 30 minutes | 1.86 | 1.89 | 2.51 |
| 60 minutes | 2.59 | 2.50 | 3.13 |

Up to half an hour, the mean beat them all. At one hour, a statistical model won by a tenth of a bike and needed seven hours of training for each lead time, 42 in total [@asnani2018, p. 32-37]. The random forest, the most popular of the three, came last, and the author suspects the missing data on weather and holidays.

Two limits: it is thirty hours of testing, on 28 and 29 June 2008, a weekend, and it is one city. There is a third, which appears only if you read the table slowly. The dissertation does not explain in detail how the mean was computed. Its error grows with the lead time, and a fixed mean for that time of day would be as wrong at ten minutes as at sixty. So it is probably a mean of recent values, and not the time-of-day average that Iolanda uses as plan B. That reading is ours.

The message for the panel survives: *bring the comparison with a modest sum before you mention a platform*. Do not claim that this study approved your plan B. Measure yours. If it is already less wrong than the model, plan B is the plan.

## "The error of one simulated day says enough"
Iolanda's sheet said 1.3 bikes of error for fifteen minutes. It came from **one** day. The next section repeats the simulation over 24 days, and the 1.3 turns out to be one of the lucky ones.

This mistake is common and cheap to repair. When a number comes from a random draw, ask for the range before you ask for more precision. An average from one day, chosen to decide four thousand a month, deserves twenty more minutes of machine time.

## "If the data has arrived, it was available"
Ask a group when the 8.15 reading became available. Most people answer "at 8.15". The reading happened at 8.15, was sent, joined a queue, was computed and was stored. Tyler Akidau and colleagues organise the subject along two axes, the time when the event happened and the time when it was processed, and show that the distance between the two keeps varying [@akidau2015, p. 3-4]. Any design with a single axis hides that distance somewhere, and it comes back as "the model was better in the test".

# rodar
## The simulation again, with more than one day and with the delay of the journey
Iolanda decided with one day. Run twenty-four, and add a question that nobody asked in the practice session: *how long is it between the reading at the station and the value being ready for the model?*

```python rodar
import random

SLOTS, DAY = 40, 1440


def day(seed):
    """One day: at each minute, -1, 0 or +1 bike."""
    r = random.Random(seed)
    n, series = 20, []
    for _ in range(DAY):
        series.append(n)
        n = min(SLOTS, max(0, n + r.choice((-1, 0, 1))))
    return series


def error(series, pace, delay=0):
    """Average and worst error, with a run every `pace` minutes."""
    e = []
    for i in range(pace + delay, DAY):
        read = i - (i - delay) % pace - delay
        e.append(abs(series[i] - series[read]))
    return sum(e) / len(e), max(e)


def measure(days=24):
    series = [day(s) for s in range(days)]
    cases = ((60, 0), (15, 0), (5, 0), (15, 5), (10, 5))
    for pace, delay in cases:
        pairs = [error(s, pace, delay) for s in series]
        means = sorted(m for m, _ in pairs)
        print(
            f"pace {pace:2}, delay {delay}:"
            f" average {sum(means) / days:.1f}"
            f" (days from {means[0]:.1f} to {means[-1]:.1f}),"
            f" worst {max(p for _, p in pairs)}"
        )


measure()
```

Compare the fifteen-minute row with no delay to the one on the sheet. The average over twenty-four days is 1.5, and the days run from 1.3 to 1.7. Iolanda's 1.3 sat at the good end. The worst minute was 12, and not 7. The decision holds: 1.5 still fits the limit of 2.

Now read the row with a five-minute delay. Collecting, computing and storing take time, and during that time the station changes. The average error rises to **2.1 and passes the limit**. The pace chosen in the lesson works only if the pipeline is almost instantaneous. With a pace of ten minutes and the same five of delay, the error comes back to 1.9.

```svg alt="Sawtooth chart of the age of the value. With no delay, the age goes from 0 to 15 minutes. With a 5-minute delay on the journey, it goes from 5 to 20. The delayed line always stays above the other." legenda="The age grows minute by minute and drops at each arrival. The delay of the journey lifts the whole drawing: not even at the best moment is the value current."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">age of the value, in minutes</text><path d="M48 44V220H390" fill="none" stroke="#a9bdd3" stroke-width="2"/><text x="40" y="187.0" font-size="15" text-anchor="end" fill="#a9b7c6">5</text><path d="M48 182H390" stroke="#2a3a4a" stroke-width="1"/><text x="40" y="111.0" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><path d="M48 106H390" stroke="#2a3a4a" stroke-width="1"/><text x="40" y="73.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><path d="M48 68H390" stroke="#2a3a4a" stroke-width="1"/><path d="M48 220L147 106L147 220L246 106L246 220L345 106L345 220" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M48 182L147 68L147 182L246 68L246 182L345 68L345 182" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="7s" repeatCount="indefinite" path="M48 182L147 68L147 182L246 68L246 182L345 68L345 182"/></circle><rect x="60" y="242" width="14" height="14" fill="#fb8b8b"/><text x="82" y="254" font-size="15" text-anchor="start" fill="#e6edf3">with a 5 min journey</text><rect x="60" y="266" width="14" height="14" fill="#6aaeff"/><text x="82" y="278" font-size="15" text-anchor="start" fill="#e6edf3">with no journey delay</text></svg>
```

The sentence for the panel changes: "the pace is fifteen minutes" becomes "**the age of the value at the moment of use is between five and twenty minutes**". The first describes the clock of whoever refreshes. The second describes what the model sees, and it alone can be compared with Keiko's limit.

## The conversation that goes on after the choice
In the first pass, Iolanda ended with the right question about training. A panel at principal level goes on for twenty more minutes. People, company and figures are still invented.

### What goes into the forecast
**Damião:** "Which features, besides the bikes there now?"

**Iolanda:** "I start with the decision. Keiko sends a lorry that takes forty minutes to get there. So I do not care how many bikes there are now. I care how many there will be forty minutes from now, and whether someone will go without."

**Damião:** "And does that change the features?"

**Iolanda:** "It does. The current number helps, and the time of day, the day of the week and the rain help as much. Those three do not run late: I know the time, and the rain forecast comes out every hour. **Only one feature on the list needs to hurry.**"

**Damião:** "You had mentioned 3 million people with sixty features each."

**Iolanda:** "I had, because it was on the sheet. Now I ask: the forecast is per station. What do I want each person's history for? It is 900 stations with some twenty features. Eighteen thousand numbers. That fits in a spreadsheet."

*Damião laughs, and she does not.* **Iolanda:** "I mean it. The 1.44 GB sum was right and answered a question nobody had asked. And keeping the journeys of 3 million people in order to forecast stations is a risk I do not want to take on for nothing."

*What was left on the table:* the horizon of the decision, which changed the question; one urgent feature in twenty; and a volume that vanished when the right key appeared.

### Where each value lives
**Damião:** "Draw it."

**Iolanda:** "Four boxes. The stations send readings. A **history** keeps them all, with both times, and never erases: a correction comes in as a new row. A **computation** runs every ten minutes and produces the twenty features. A **current table**, with one row per station, is what the model reads. Training reads the history, with the same definition as the computation."

**Damião:** "Why not train with the current table?"

**Iolanda:** "Because it has forgotten. It knows only the value now."

**Damião:** "And the same definition, how do you guarantee it?"

**Iolanda:** "One file, called by both sides. And a proof: every forecast records the features it used. Once a day, I recompute a sample from the history and compare it with what was used. If more than one in a thousand differ, someone looks."

This is the rule from the Google guide cited in the first pass, with a practical advantage reported in the same text: teams that measured the difference were sometimes surprised [@googlerules, rule 29].

### The correction that arrives late
**Damião:** "The sensor at station 214 froze at 8.15 and said 9. At 9.10 someone corrected it to 5. Which one do you train with?"

**Iolanda:** "With 9."

**Damião:** "But 9 is wrong."

**Iolanda:** "It is. But at 8.20 the model was seeing 9, and at 8.20 tomorrow it will also see whatever the sensor says. If I train with 5, I teach the model to trust sensors that never freeze. The 5 has another use: it is the **right answer**, what I want the model to get. In the input, the value seen. In the label, the value corrected."

*What was left on the table:* the same correction has two opposite uses, and swapping them is the most common mistake in this lesson. The section "Line by line" shows the query.

### When a part stops
**Damião:** "The computation has stopped. What appears?"

**Iolanda:** "Each value carries its age. Up to thirty minutes, normal use. Beyond that, the average for the time of day, with the mark on the screen. If the rain is missing, I go on without it, because I measured that it makes little difference. If the number of bikes is missing at more than a fifth of the stations, the screen warns Keiko that the forecast is blind in that district."

**Damião:** "And when it comes back? Everything at once?"

**Iolanda:** "First the stations where a shortage hurts most. I do not yet know the best order."

Iolanda's doubt has become research. Lu Yi and colleagues simulated features coming back after an outage and saw that the order of repair changes the loss accumulated until the end, sometimes by a lot. They also saw that switching a feature on as soon as it is ready, with the others still on their reserve values, can make the forecast **worse** for a while [@yi2026b, p. 1]. The model learned to use them together. This is a simulation, in a manuscript that, as far as we know, has not yet been through peer review.

### The question that brings the case down
**Damião:** "Last one. The hospital station was empty from 7 to 9 every day, for three months. How many bikes does your model say it needs?"

Iolanda opens her mouth and closes it. **Iolanda:** "Few. Because I count pick-ups, and nobody picks up from an empty station. My data says there is no demand."

**Damião:** "And what does the lorry do?"

**Iolanda:** "It goes somewhere else. And tomorrow the station is empty again. I have designed a machine that **proves itself right** by leaving people without bikes."

*What was left on the table:* the most serious failure in the case has nothing to do with delay. No refresh pace repairs data that does not record who gave up. The section "Break it on purpose" shows what to do.

## The question with no diagram
Damião closes his notebook. "Now I am Celina, the operations director. I want to see something else." The next scene often decides principal and director posts, and almost nobody practises for it. Everything is still invented.

**Damião (Celina):** "I have two areas fighting. Operations says a station is *short* when it has zero bikes. The app team, Tadeu's, says it is when it has fewer than three. On one dashboard, 4% of the stations are short of bikes. On the other, 13%. Both showed me their chart in the same meeting. You are going to make a single definition, aren't you? That is what the platform is for."

**Iolanda:** "Before I answer, I need to know what each of them loses if the other's definition wins."

**Damião (Celina):** "Keiko has a target: under 5%. With Tadeu's sum, she misses it without having done anything different. And Tadeu shows 'few bikes' in the app. If the rule is zero, a person walks to the station and finds two broken ones."

**Iolanda:** "Then neither of them is wrong, and neither is being difficult. These are two questions with the same name. Keiko asks whether the lorry failed. Tadeu asks whether it is worth the walk."

**Damião (Celina):** "I want *one* number."

**Iolanda:** "I can give you one number per question. I would keep two values with different names: `station_empty` and `station_running_low`. Each with an owner: Keiko and Tadeu. The lorry model uses the count, which serves both. What I will not do is choose the definition on my own and call it a technical decision. That would change Keiko's target from inside a file."

**Damião (Celina):** "And if I tell you to choose?"

**Iolanda:** "Then the decision is yours, and I help with a recommendation. I would say: for the target, keep *empty*, because the 5% was agreed with it. If you want the stricter one, change the definition and the target **on the same day**, with Keiko in the room. And I would write down who ends up worse off with the choice."

**Damião (Celina):** "Tadeu will say you protected Keiko."

**Iolanda:** "He may. That is why I would talk to both beforehand, separately, with the same sheet. And I would ask him what was missing from my summary of his problem. If he learns of the choice from the dashboard, I got it wrong, even if the choice is right."

*What was left on the table:* each side's interest, stated with respect; the border between what is hers and what belongs to the director; and a price, two values to maintain instead of one.

### The second blow, one chair higher
**Damião:** "I am changing the chair. The director is you. Three teams would use the platform. It costs a base of 9 thousand a month, plus 1.5 thousand per team. Each team, on its own, spends 4 thousand to build its own. Everyone wants to use it, nobody wants to pay. What do you do?"

**Iolanda** writes. "Three on their own: 12 thousand. All three on the platform: 13.5. **It does not pay yet.** With four teams, 16 against 15. So I do not ask anyone for money now."

**Damião:** "The head of technology has already announced the platform."

**Iolanda:** "Then I need to speak to him today, before I show the sum to anyone else. I bring a way out that he can defend: we start with the part that is useful with three teams, the written definition and the history with two times, and we write down what would make us build the rest. If I show the sum in the meeting with everyone, I win the argument and lose the person the project depends on."

**Damião:** "Isn't that hiding it?"

**Iolanda:** "It would be, if the sum never reached the meeting. It does. What changes is the order: first the person who put his name to it, then the room, on the same day and with the same number. If he asks me to take the number off the sheet, I say no."

A principal is assessed here for *seeing both interests and not deciding what is not theirs*. A director is assessed for *deciding, funding and answering for whoever lost*. The same scene, two yardsticks. What each level needs to show is in [aula:senioridade]; questions on leadership and culture are in [aula:lideranca].

## What Damião wrote
- **Understands the problem.** "Changed the question from *now* to *forty minutes from now*."
- **Judgement.** "Threw away 3 million rows from her own sum. Defended a table of 900."
- **Time.** "Separated input from label in the late correction. That is rare."
- **Failure.** "Did not see the hidden demand by herself. When I asked, she got to the whole cycle in two sentences."
- **People.** "Asked what each one would lose before proposing. Gave the director's decision back to the director. Refused what I asked, politely and with a reason."
- **Doubt.** "Spoke of listening to Keiko and Tadeu. Did not mention whoever takes the lorry out at five in the morning, or whoever lives near the hospital."

# linhas
## The error grows with the root of the age
Iolanda's sheet has three points: a day, fifteen minutes, a stream. Between them there is a curve, and knowing its shape lets you answer any "what about ten?" without running anything.

::: teorema Error of an old value in a random walk
If at each minute the number changes by an independent step with mean zero and variance $\sigma^2$, and the value read is $a$ minutes old, then the average error, for large $a$ and far from the edges, is
$$ E\,\lvert X_t - X_{t-a} \rvert \approx \sigma \sqrt{\frac{2a}{\pi}} $$
:::
::: demonstracao
The difference $X_t - X_{t-a}$ is the sum of $a$ independent steps. It has mean zero and variance $a\sigma^2$. By the central limit theorem, it approaches a normal distribution with that standard deviation, $\sigma\sqrt{a}$. The average absolute value of a normal with mean zero and standard deviation $s$ is $s\sqrt{2/\pi}$. Replacing $s$ with $\sigma\sqrt{a}$ gives the result. $\blacksquare$
:::

In the lesson's random draw, the steps are $-1$, $0$ and $1$ with equal chances, so $\sigma^2 = 2/3$, and the error is close to $0.65\sqrt{a}$.

The root has a consequence that goes against intuition: **to halve the error, the age has to fall to a quarter**. The first improvements in pace pay a lot, and the last ones almost nothing. That is why the daily batch is so poor, and the stream so little better than fifteen minutes.

The edge matters too. The station goes from 0 to 40, and the number bumps into the ends. That is why the daily batch is wrong by about twelve on the sheet, and not by the sixteen that the root would give. And the random walk has no morning or afternoon. If the station loses three bikes every ten minutes at the peak, the predictable part of the error grows **in a straight line** with the age. Measure the two regimes separately: the day's average hides the peak, which is when Keiko decides.

## The journey ages the value too
If the runs happen every $\Delta$ minutes and the journey takes $d$, the age at use goes through every value between $d$ and $d + \Delta$. The average of the error comes from an integral:

$$ \bar{E}(d, \Delta) = \frac{1}{\Delta} \int_d^{d+\Delta} \kappa \sqrt{a}\; da = \frac{2\kappa}{3}\cdot\frac{(d+\Delta)^{3/2} - d^{3/2}}{\Delta}, \qquad \kappa = \sigma\sqrt{2/\pi} $$

With $d = 0$ and $\Delta = 15$, it gives 1.7. With $d = 5$, 2.3. The simulation showed 1.5 and 2.1, a little less, because it counts whole minutes and the minute of arrival has age zero. The difference between the two cases is the same.

The study of the age of data became a branch of communication theory. Roy Yates and colleagues bring the results together and open with a warning that fits our room: updating on time is not the same as using the network to the full, nor the same as delivering with the smallest delay [@yates2021, p. 1]. Whoever sends updates too fast creates a queue, and the queue ages everything in it. Yin Sun and colleagues show a case in which **waiting a little before sending** leaves the destination fresher than sending without a pause [@sun2017, p. 1-2]. If your stream is congested, a faster pace makes the age worse.

## The horizon of the decision weighs more than the delay
Iolanda said the lorry takes forty minutes. Put that into the sum. Using the last number to guess what there will be $h$ minutes from now, with a value of age $a$, is as wrong as a value of age $h + a$.

| Design | Error about *now* | Error about *40 minutes from now* |
|---|---|---|
| Pace of 15, journey of 5 | 2.3 | 4.7 |
| Pace of 10, journey of 5 | 2.0 | 4.6 |
| Stream, journey of 1 | 0.7 | 4.2 |

The values come from the formulas above. The left column suggests that the stream is three times better. The right one says it improves the decision by a little over a tenth. **Almost all the error comes from the future, and no platform refreshes the future.**

This creates a problem with Keiko's limit. She accepts being wrong by two bikes, and the sheet compared that limit with the error about *now*. What she feels is the error about *the lorry's arrival*. Measured that way, none of the three designs fits. Either the limit is another one, or the forecast needs more than the last number: time, rain, day of the week. That is where a model earns its salary. Asking "the limit of two applies to when?" should have come before any curve.

## The right pace is seldom a round number
Suppose the monthly cost has a fixed part and a part per run. The figures on the sheet match 870 fixed plus 47 thousand divided by the pace in minutes: fifteen minutes give 4 thousand, and a day, 900.

```svg alt="Two curves against the pace in minutes. The error rises slowly as the pace lengthens and crosses the limit of 2 near 22 minutes. The cost falls fast. A dot marks the stream, at 15 thousand, at the point where a batch of a little over three minutes costs the same." legenda="With no delay on the journey. To the left of a little over three minutes, the hurried batch costs more than the stream. To the right, each extra minute saves less and less."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M46 34V206H390" fill="none" stroke="#a9bdd3" stroke-width="2"/><path d="M57 206L67 186L78 173L88 164L99 156L110 150L120 143L131 138L141 133L152 128L163 123L173 119L184 115L194 111L205 107L216 104L226 100L237 97L247 94L258 90L269 87L279 84L290 81L300 79L311 76L322 73L332 70L343 68L353 65L364 62L375 60" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M83 56L88 73L94 87L99 98L104 107L110 115L115 121L120 126L126 131L131 135L136 139L141 142L147 145L152 148L157 150L163 152L168 154L173 156L178 157L184 159L189 160L194 162L200 163L205 164L210 165L216 166L221 167L226 168L232 169L237 169L242 170L247 171L253 172L258 172L263 173L269 173L274 174L279 174L284 175L290 175L295 176L300 176L306 177L311 177L316 178L322 178L327 178L332 179L338 179L343 179L348 180L353 180L359 180L364 180L369 181L375 181" fill="none" stroke="#facc15" stroke-width="3"/><path d="M46 82H390" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="141.39999999999998" y="75" font-size="15" text-anchor="start" fill="#34d399">limit of 2</text><text x="99.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="152.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="205.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="258.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="364.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="218" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">pace, in minutes</text><text x="388" y="40.46924624702919" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">average error</text><text x="388" y="168.8" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">cost per month</text><text x="93.298" y="50.5" font-size="15" text-anchor="start" fill="#e6edf3">stream: 15 thousand</text><circle cx="81" cy="48" r="6" fill="#e6edf3"/></svg>
```

Three readings come out of the drawing.

**Fifteen was a comfortable choice.** With no delay on the journey, twenty minutes would still fit the limit, for 3.2 thousand. With five minutes of delay, the pace of ten is the one that fits, for 5.6 thousand. Investing in a shorter journey may work out cheaper than speeding up the runs.

**The hurried batch loses to the stream.** The cost of the runs passes 15 thousand when the pace drops below 3.3 minutes. From there on, whoever needs speed should change the machine, and not the timetable.

**There is an optimum, if someone says what a bike of error costs.**

::: teorema Optimal pace
If each run costs the equivalent of $b/\Delta$ a month, and each unit of average error costs $L$ a month, with error $\tfrac{2}{3}\kappa\sqrt{\Delta}$, the total cost is smallest at
$$ \Delta^* = \left(\frac{3b}{L\,\kappa}\right)^{2/3} $$
:::
::: demonstracao
The total is $T(\Delta) = b/\Delta + \tfrac{2}{3} L \kappa \Delta^{1/2}$. The derivative, $-b/\Delta^2 + \tfrac{1}{3} L\kappa \Delta^{-1/2}$, is negative for small $\Delta$, positive for large $\Delta$, and vanishes only once, when $\Delta^{3/2} = 3b/(L\kappa)$. $\blacksquare$
:::

The formula is more useful backwards. Choosing fifteen minutes amounts to saying that one bike of average error costs about 3.7 thousand a month. Does Keiko agree with that figure? If she says one thousand, the right pace is 36 minutes. If she says ten thousand, it is less than eight. **The question "what pace?" is the question "how much does being wrong hurt?" in different clothes.**

## Not every station deserves the same pace
The 900 stations are treated alike in almost every design. Suppose there is a budget of $B$ refreshes per minute, and that each station $i$ has a weight $w_i$, how much an error there hurts, and a restlessness $\sigma_i$.

::: teorema Sharing out a refresh budget
Among all rates $r_i > 0$ with $\sum r_i = B$, the sum $\sum w_i \sigma_i\, r_i^{-1/2}$ is smallest when $r_i$ is proportional to $(w_i \sigma_i)^{2/3}$.
:::
::: demonstracao
The pace of the station is $\Delta_i = 1/r_i$, and its error is proportional to $\sigma_i r_i^{-1/2}$. Each term is convex in $r_i$, and the constraint is linear; so a point where the derivatives are equal is the minimum. The derivative of $w_i\sigma_i r_i^{-1/2}$ is $-\tfrac12 w_i\sigma_i r_i^{-3/2}$. Setting it equal to a constant gives $r_i^{3/2} \propto w_i\sigma_i$. $\blacksquare$
:::

A station eight times more important deserves **four** times more refreshes, and not eight. An example with invented numbers: a hundred central stations with product 30, eight hundred quiet ones with product 1, and the same budget as fifteen minutes for everyone. The best split gives three minutes to the central ones and close to half an hour to the others. The weighted error falls by a third, at no cost.

Wooders and colleagues do this in a real system: they use the error observed in the forecast to decide which key to refresh. In one case, they reduced the error by up to 32.7%, or the computing cost by up to 1.6 times [@wooders2023, p. 1]. The theory of ageing copies is older than features. Junghoo Cho and Hector Garcia-Molina asked, in 2000, how often to copy each item of a database, and reached advice that seems to contradict ours: with a small budget, it pays to give up on whatever changes too fast [@cho2000, p. 13-15].

Both results are right, because they measure different things. Cho and Garcia-Molina count a copy as current or stale, with nothing in between. What changes every second is never current, and spending on it is waste. Here, a slightly old value is slightly wrong, and refreshing it pays. **The measure you choose decides who gets attention.** It is better for the panel to hear this from you before they ask.

The best split raises an objection that the formula does not see. If the weight is revenue, the outlying districts stay half an hour behind for ever. Whoever defines $w_i$ is deciding who is served well.

The objection can be priced. Require that no station goes beyond twenty minutes and give what is left to the central ones: they get five minutes instead of three. The weighted error falls by 30%, and not 35%. **Protecting the outskirts cost five points.** A director can decide with that number. With the sentence "it would be unfair", she cannot.

## What changes slowly needs another sum
The station's district does not wander; it switches now and then. If the changes happen at random, $\lambda$ a day on average, and the copy is rebuilt every $\Delta$ days, it is current, on average, for a share of the time equal to

$$ \frac{1}{\Delta}\int_0^\Delta e^{-\lambda a}\, da = \frac{1 - e^{-\lambda\Delta}}{\lambda\Delta} $$

because $e^{-\lambda a}$ is the chance that nothing changed in $a$ days. "Station under maintenance" changes once a week. With a daily batch, the copy is right 93% of the time. In the other 7%, the model sends bikes to a closed station. That value should not come from any batch: it changes seldom, and it changes through someone's **act**. Whoever closes the station says so. One event per change costs next to nothing and is always current.

The rule that remains: *what wanders, refresh by the clock; what switches through an act, refresh by the act*.

## Two times per row, in one query
The conversation about the frozen sensor becomes code. The table stores when each reading happened and when it arrived. Two forecasts are made, at 8.20 and at 8.40.

```sql rodar
create table readings (
  happened time, arrived time, bikes int
);
insert into readings values
  ('08:00', '08:01', 12),
  ('08:15', '08:16', 9),
  ('08:15', '09:10', 5),
  ('08:30', '08:52', 2);
create table forecasts (made time);
insert into forecasts values ('08:20'), ('08:40');

select
  p.made,
  (select l.bikes from readings l
    where l.happened <= p.made
    order by l.happened desc, l.arrived desc
    limit 1) as one_clock,
  (select l.bikes from readings l
    where l.happened <= p.made and l.arrived <= p.made
    order by l.happened desc, l.arrived desc
    limit 1) as two_clocks
from forecasts p
order by p.made;
```

The column `one_clock` looks only at when the fact happened. At 8.20 it returns 5: the correction that would arrive only at 9.10. At 8.40 it returns 2, which arrived only at 8.52. Both are **information from the future**. The column `two_clocks` returns 9 both times, which is what the model was in fact seeing.

```svg alt="Two timelines. Above, when it happened: 08:15 and 08:30. Below, when it arrived: the 9 at 08:16, the 2 at 08:52 and the 5 at 09:10. A vertical line marks the 08:20 forecast. Only the 9 arrived before it." legenda="Follow the purple line down. Whatever lies to its right did not exist for the model, even if it had happened before."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="14" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">happened</text><text x="14" y="206" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">arrived</text><path d="M30 80H392" stroke="#6aaeff" stroke-width="3"/><path d="M30 160H392" stroke="#34d399" stroke-width="3"/><path d="M66 80L72 160" stroke="#e6edf3" stroke-width="2"/><circle cx="66" cy="80" r="6" fill="#e6edf3"/><circle cx="72" cy="160" r="6" fill="#e6edf3"/><path d="M66 80L358 160" stroke="#fb8b8b" stroke-width="2"/><circle cx="66" cy="80" r="6" fill="#fb8b8b"/><circle cx="358" cy="160" r="6" fill="#fb8b8b"/><path d="M146 80L263 160" stroke="#facc15" stroke-width="2"/><circle cx="146" cy="80" r="6" fill="#facc15"/><circle cx="263" cy="160" r="6" fill="#facc15"/><path d="M93 34V206" stroke="#c084fc" stroke-width="3" stroke-dasharray="7 5"/><text x="97.0" y="28" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">forecast, 08:20</text><text x="60.5" y="182" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">9</text><text x="262.6" y="182" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">2</text><text x="358.0" y="182" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">5</text><text x="150.0" y="68" font-size="15" text-anchor="start" fill="#a9b7c6">08:30</text><text x="358.0" y="140" font-size="15" text-anchor="end" fill="#a9b7c6">09:10</text></svg>
```

The detail that surprises users of ready-made platforms: the one-clock query is the **default** in at least one of the most widely used. The Feast documentation, read on 30 December 2026, says that the historical join constrains only the time of the event, and that a value corrected later may be returned. To require both times you have to ask, with the parameter `filter_by_created_timestamp=True` [@feast]. Nobody hid anything: it is written down. But a person who reads "point-in-time correct" and does not pass the parameter builds a training set that saw corrections the model will not see.

## Training with the late value: how much you gain
Damião ended the first pass with that question, and the answer was "with the late one". It can be proved right, and its worth can be measured.

::: teorema The best use of a late value
Let $Y$ be what you want to forecast, $X$ the current value and $V$ the value seen, with delay. Among all functions of $V$, the one that minimises the mean squared error is $m(V) = E[Y \mid V]$. A function $f$ learned with $X$ and applied to $V$ has an extra error of exactly $E\bigl[(f(V) - m(V))^2\bigr]$.
:::
::: demonstracao
For any function $f$, write $Y - f(V) = (Y - m(V)) + (m(V) - f(V))$. When you square and take the average, the cross term is $2E[(Y - m(V))(m(V) - f(V))]$. With $V$ fixed, the second factor is constant, and the first has mean zero, by the definition of $m$. The term vanishes. What remains is $E[(Y-m(V))^2] + E[(m(V) - f(V))^2]$. The first part does not depend on $f$; the second is zero only when $f = m$. $\blacksquare$
:::

How much is that second part worth? Take $X$ and $V$ with the same variance and correlation $\rho$, and $Y$ proportional to $X$ plus some noise. The error caused by the delay is proportional to $2(1-\rho)$ when you train with the right value and to $1 - \rho^2$ when you train with the late one. The ratio between the two is $(1+\rho)/2$.

| Correlation between the value seen and the current one | Error from the delay that the right training removes |
|---|---|
| 0.95 | 2.5% |
| 0.80 | 10% |
| 0.50 | 25% |

The result is a little uncomfortable. **For a short delay, training with the late value hardly changes the error.** So why did the first pass show two warnings turning into one? Because there the station was emptying. There was a trend, and the value seen was always wrong **in the same direction**. An error with a direction is a bias, and the right training removes it entirely. An error that swings both ways is noise, and no training removes it.

The practical rule stands, with a sharper reason: train with the value seen because it costs the same and protects you in the case with a trend, which is exactly the peak hour.

## The size, redone with the right key
The sum in the first pass, 3 million people, 60 features and 8 bytes, gave 1.44 GB. It left out the **writing**. Rebuilding everything every fifteen minutes means 3 million rows in 900 seconds, or 3,300 a second, day and night, for people most of whom have not opened the app. That is 138 GB written a day to maintain 1.44 GB.

Two ways out, in order. The first is Iolanda's: the key is the station, there are 900 rows, and the subject is closed. The second, when the person really is the key, is to refresh only those who moved and to compute on the spot whatever depends on the request. Martínez and colleagues separate the two cases with names of their own, reusable transformation and on-demand transformation, and warn against a third: storing the feature already normalised for one model forces you to rewrite everything when the mean changes [@martinez2024, p. 2-3].

## A single definition also hands out power
Keiko and Tadeu were arguing about zero or three bikes. It looked like a conversation about names. It was about who gets to say that things are going well.

Lynne Markus showed this mechanism in 1980, in two information systems. When a system changes who can see what, whoever loses their position resists, and the resistance speaks the language of technology. The story is in [aula:tecnicapolitica]. What matters here is what it predicts for a feature platform: *the team that loses the definition will complain about the format, the delay and the documentation*. The complaints may be true. Meeting them does not close the matter.

Philippe Aghion and Jean Tirole supply the missing piece. They separate **formal** authority, the right to decide, from **real** authority, the actual control. The second follows information: whoever knows more ends up deciding, because the other side rubber-stamps [@aghion1997, p. 1]. Read the scene with that in mind. Celina holds formal authority over what *short* means. Whoever writes the feature file holds the real one. If Iolanda chose on her own, nobody would notice for months, and she would have changed a colleague's target without a mandate. That is why the director's question goes back to the director.

### What it costs to leave the weight open
Go back to the weights $w_i$, which decide who waits three minutes and who waits half an hour. Suppose there is no written rule and the platform team decides case by case. What will the other areas do?

Paul Milgrom and John Roberts gave a name to what happens: **influence costs**. They are the time spent trying to move the decision, the worse decisions that come out of it and the cost of the defences against it [@milgrom1990, p. 58 and 80]. They point out that nobody needs to act in bad faith. Whoever decides depends on information from those who will be affected, and it is natural for each to tell the part that favours them [@milgrom1990, p. 81].

A small model shows how large this can get.

::: teorema Contest for a privilege
$n$ equal areas compete for a fast-refresh slot worth $V$ to whoever wins it. Each area $i$ spends $x_i$ on meetings and requests, and its chance of winning is its part of the total effort, $x_i / \sum_j x_j$. In the equilibrium where all spend the same, each spends $V(n-1)/n^2$, and the whole group spends
$$ V \, \frac{n-1}{n} $$
:::
::: demonstracao
Let $Y$ be what the others spend. Area $i$ chooses $x$ to maximise $V x/(x+Y) - x$. The derivative, $V Y/(x+Y)^2 - 1$, decreases with $x$; the maximum is where it vanishes, that is, at $V Y = (x+Y)^2$. If all spend $x$, then $Y = (n-1)x$ and $V(n-1)x = n^2 x^2$. So $x = V(n-1)/n^2$. Adding $n$ areas gives the total. $\blacksquare$
:::

With four areas and a slot worth 12 thousand a month, the group burns 9 thousand to decide who gets it. **Three quarters of the prize turn into meetings.** The model is crude: it assumes that effort buys chance, that all areas are equal and that the effort informs nobody. In life, a good request carries useful information. What the model shows well is the direction. The more areas and the more open the criterion, the more of the value disappears in the contest.

The defence described by Milgrom and Roberts is to limit the freedom of the decision maker on purpose, even if a decision here and there comes out worse [@milgrom1990, p. 81-83]. For Iolanda, that is one page: the weight is the number of people who depend on the station, measured by the *rate*, with a floor of twenty minutes for everyone; a review every three months; exceptions only in writing, with an end date.

### What makes the rule acceptable
A rule can be good and be received as an imposition. Jason Colquitt and colleagues brought together 183 studies on justice in organisations. One result goes against the advice most often repeated. *Having a voice* in the process is related to seeing it as fair. But the relation is weaker than that of a set of criteria proposed by Gerald Leventhal, which includes being consistent, avoiding self-interest, using accurate information and being open to correction [@colquitt2001, p. 426 and 435].

Translate that into the room. Listening to Tadeu and carrying on is not much. It is more convincing to show that the same rule applied to the director's own area, that the number used is right and that there is a date for reviewing it. These are correlations, nearly all from questionnaires, and a rule can be fair and mistaken at the same time.

### Reuse is a common good, and someone has to pay for it
The promise of *reuse* has an incentive problem that fits in two lines. Leaving a feature ready for other teams costs $r$ to whoever created it: a clear name, a description, an alarm, answering questions. Each of the other $m$ teams saves $s$. For the company it is worth it when $m\,s > r$. For whoever pays $r$, the gain is zero, whatever $m$ is. If nothing else changes, nobody does it, and the platform becomes a warehouse of features with no owner.

With $r$ of three days, $s$ of two days and three interested teams, the company leaves six days on the table in order to save three. Whoever shows this to the board is not asking for goodwill. They are asking for the cost to follow the benefit.

Elinor Ostrom studied groups that looked after a common resource well for a long time, and found this rule among those that kept recurring: the distribution of costs is proportional to that of benefits. Another is that the people affected take part in changing the rules [@ostrom2009, p. 422]. She studied water, fishing and pasture. A definition does not wear out with use, and the comparison stops there. What wears out is the *time of whoever maintains it*, and that behaves like the water.

In practice, three arrangements work at different sizes. The team that creates gets its time back, as a recognised target. Those who use pay a small part. Or a central team maintains it, with its own budget. The first suits a few teams; the last pays only from the point where the sum in the section "Watch it unfold" turns, four teams with the figures there. The design of owners is in [aula:donos], and charging by use in [aula:showback].

# quebre
## The data that agrees with any decision
Iolanda said she had designed a machine that proves itself right. That can be demonstrated, and the proof is short.

A lorry shares out $S$ bikes among stations, every night. At station $i$ the demand is $D_i$, and nobody sees it. The system sees the pick-ups. If there were $x_i$ bikes, $\min(x_i, D_i)$ left. The next night, the lorry shares them out in proportion to what left.

::: teorema In scarcity, the split confirms itself
If $x_i \le D_i$ at every station, with $\sum x_i = S$, the next night's split is the same as today's. And this holds for **any** split with that property.
:::
::: demonstracao
If $x_i \le D_i$, exactly $x_i$ bikes leave. The pick-ups add up to $S$. The part that falls to station $i$ is $S \cdot x_i / S = x_i$. $\blacksquare$
:::

Read what is written there. The data does not say whether the split is good. It hands back the split it was given. If someone began by sending little to the hospital, the history goes on to say that the hospital needs little, for ever, and with perfect numbers.

```python rodar
DEMAND = {"centre": 10, "hospital": 10}  # people per day
FLEET = 16  # bikes the lorry shares out every night


def one_day(stock):
    """What the system sees: pick-ups and share of day with bikes."""
    seen = {}
    for place, has in stock.items():
        left = min(has, DEMAND[place])
        open_ = min(1, has / DEMAND[place])
        seen[place] = (left, open_)
    return seen


def share_out(weights):
    total = sum(weights.values())
    return {k: FLEET * p / total for k, p in weights.items()}


def run(stock, corrects, days=30):
    for _ in range(days):
        seen = one_day(stock)
        weights = {k: left / open_ if corrects else left for k, (left, open_) in seen.items()}
        stock = share_out(weights)
    return stock


for hospital in (2, 4, 7, 8):
    start = {"centre": FLEET - hospital, "hospital": hospital}
    raw = run(start, corrects=False)["hospital"]
    fair = run(start, corrects=True)["hospital"]
    print(
        f"hospital starts with {hospital}:"
        f" by pick-ups, it ends with {raw:.1f};"
        f" by the rate, with {fair:.1f}"
    )
```

The two stations have the **same** demand, ten people a day, and there are bikes for sixteen. Eight each would be fair. Guided by pick-ups, the lorry leaves the hospital with six when it starts with two or four, and with seven when it starts with seven. The system improves a little and gets stuck. Run it for thirty days or for three hundred: it does not change.

The last column uses the **rate**: pick-ups divided by the share of the day when there were bikes. If four bikes ran out in four tenths of the day, the pace was ten a day. In one night, the split reaches eight and eight. No new model came in. A missing feature did: *how long the station was empty*.

```svg alt="Cycle of four boxes. The empty station produces zero pick-ups, which produce a forecast of low demand, which sends the lorry elsewhere, and the station stays empty. In the centre: those who left do not appear." legenda="Follow the arrows once around. No box is faulty. What is missing sits in the middle, and none of them records it."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M80 45H320V195H80Z"/></circle><rect x="20" y="20" width="120" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="80.0" y="41" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Station</text><text x="80.0" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">empty</text><rect x="260" y="20" width="120" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="320.0" y="41" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Data</text><text x="320.0" y="60" font-size="15" text-anchor="middle" fill="#a9b7c6">0 pick-ups</text><rect x="260" y="170" width="120" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="320.0" y="191" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Forecast</text><text x="320.0" y="210" font-size="15" text-anchor="middle" fill="#a9b7c6">low demand</text><rect x="20" y="170" width="120" height="50" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="80.0" y="191" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Lorry</text><text x="80.0" y="210" font-size="15" text-anchor="middle" fill="#a9b7c6">goes elsewhere</text><path d="M140 45L259 45" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="259.0,45.0 250.0,40.0 250.0,50.0" fill="#94a3b8"/><path d="M320 70L320 169" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="320.0,169.0 315.0,160.0 325.0,160.0" fill="#94a3b8"/><path d="M260 195L141 195" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="141.0,195.0 150.0,200.0 150.0,190.0" fill="#94a3b8"/><path d="M80 170L80 71" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="80.0,71.0 85.0,80.0 75.0,80.0" fill="#94a3b8"/><text x="200" y="115" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">those who left</text><text x="200" y="135" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">do not appear</text></svg>
```

### What is known about this cycle outside the lesson
The repair by the rate is old in bike-sharing research. Alice Paul, Kyran Flynn and Cassandra Overney describe it as the custom of the first studies, and show what it misses: someone who finds the station empty may walk to the next one and appear as demand *there* [@paul2023, p. 3 and 12]. Daniele Gammelli and colleagues call the data **censored**, because supply clips demand, and tested models with 379 days of rentals in Copenhagen. They clipped data on purpose, so as to know the answer. With light clipping, the ordinary model and the one that knows about the clipping drew level. With heavy clipping, the ordinary one came to believe the clipped number [@gammelli2020, p. 10-12].

Danielle Ensign and colleagues studied the same shape in a place where it hurts more: programs that send the police where more crime was *discovered*. They proved, in a model, that the system can keep going back to the same neighbourhood, whatever the true rate. Incidents reported by residents soften the cycle and do not remove it [@ensign2018, p. 1]. Their remedy is a relative of ours: give less weight to what was seen where people looked more [@ensign2018, p. 7-8]. Juan Perdomo and colleagues studied the general case, in which the forecast changes what it tries to forecast, and the conditions for retraining to reach a stable point [@perdomo2020, p. 1]. Stable, like the hospital with six bikes, does not mean good.

Brazilian work knows the imbalance. Natália Campos, at CEFET-MG in Minas Gerais, compared models that forecast demand from trips and weather, and opens by recalling that a station with no bikes pushes people to other transport [@campos2025]. The abstract, which is what we read, does not say whether that lost demand was recovered in the sum. It is the first question we would ask her.

## Five per cent from each region
Providence, in the United States, required every shared-scooter company to have at least 5% of its trips in each of five regions. The city did not want the service to stay only in high-demand neighbourhoods [@paul2023, p. 2]. The companies often missed the target. And the city could not answer the question that mattered: **was it short of scooters, or short of people who wanted them?** [@paul2023, p. 5].

Pause there for a moment. The same table of trips served both versions. The company could say "there is no demand". Residents could say "there is never a scooter". Neither was lying, and the data did not tell one from the other. The research team worked with the city to estimate demand instead of counting trips.

Three lessons for whoever designs.

**The missing feature takes sides.** Without a record of the empty time, the doubt favours those already served well. Choosing what to measure was a political decision before it was a technical one, even if nobody took it on purpose.

**A target on trips punishes the wrong thing.** A company that fills the region with scooters and finds no riders misses the target. Another, which puts out a few and rents them all, misses it too. A target on *availability* tells the two apart. Targets that change what they measure belong to [aula:goodhart].

**Those left out do not show up as an error.** Débora Benedini compared people who ride their own bikes and shared ones in São Paulo. In the abstract, extending the infrastructure seems to attract groups who had not thought of cycling before, such as women and people on low incomes [@benedini2018]. Tomorrow's demand depends on today's supply. A model trained on yesterday has no way of saying so.

## The future that walks in through the front door
The one-clock query, in the section "Line by line", used a correction that had not yet arrived. That mistake has a name, **leakage**, and it has a census.

Sayash Kapoor and Arvind Narayanan gathered reviews from 17 fields of science and counted 294 papers affected by some kind of leakage. They then redid studies on forecasting civil wars that had reported an advantage for complex models. Once the mistake was corrected, the advantage vanished [@kapoor2023]. The preliminary version of the same work spoke of 329 papers; the number that counts is the journal's.

Eric Breck and colleagues describe the variant that lives in feature platforms. A feature is the number of clicks on an advertisement. In use, the model sees the clicks at that instant. Weeks later, someone builds the training set by querying the same table, which now includes the clicks that came **afterwards**. They call it time travel [@breck2019, p. 6]. No line of code is wrong. The table changed between the two readings.

The same paper brings the opposite case, with a price. In Google Play, some features existed in training and were always missing from the record of use. Removing the difference raised installations from the shop's main page by 2% [@breck2019, p. 9]. This is the company telling its own success, in one case. The detail that matters is another: before that, *nothing was broken*.

## Three million journeys that nobody needed to keep
In the conversation, Iolanda changed the key: from 3 million people to 900 stations. She said it was less work. It was also less possible harm.

Yves-Alexandre de Montjoye and colleagues studied fifteen months of location data from one and a half million people, with hourly records and the precision of telephone masts. Four points in space and time were enough to single out 95% of them. Making the data coarser helped little [@montjoye2013]. Singling out is not naming, and the missing step is usually short: whoever knows where you live and work already has two of the four points.

The LGPD, Brazil's data protection law, asks that processing be limited to the minimum needed for its purpose. It also says that anonymised data counts as personal again if the anonymisation can be reversed with reasonable effort [@lgpd, art. 6, III, and art. 12]. Forecasting a *station* needs nobody's journey. Applying the law to a case is work for the legal team. Choosing a key that makes the discussion unnecessary is work for whoever designs.

In front of a panel, this is one of the few answers that improves cost, time and risk at once. Say all three.

## The limit that nobody can meet
Iolanda's decision says to use plan B when the value is older than thirty minutes. Someone careful proposes to tighten it: "let us require five minutes".

Amit Rajula dealt with this in 2026, with two small and useful sums. The maximum age of a value is the sum of the journey, the pace and the reading delay. The **minimum** is the journey plus the reading. A limit below the minimum is never met: the feature lives on plan B, and that does not depend on which plan B you choose [@rajula2026, p. 4].

Put in Iolanda's numbers. The journey is five minutes, and the pace, fifteen. The age runs from five to twenty. With a limit of thirty, nothing falls. With a limit of twelve, whatever is between twelve and twenty falls: eight minutes in fifteen, **53% of the time**. With a limit of four, everything falls, always. The dashboard would say "system up". The model would be using the average for the time of day in every forecast.

Rajula simulated five features and saw the decision error jump from 0.4% to 92% when the limit was tightened by two hundredths [@rajula2026, p. 5]. The fall reappeared in a system built from real programs, under a synthetic load [@rajula2026, p. 6-7]. It is a manuscript by a single author, with no peer review that we know of, and the decision rule was artificial. The sum for the minimum limit, though, anyone can redo.

The same work carries a warning for people who simulate. When the clock of the requests and the clock of the refreshes tick together, the simulation always reads at the best instant and **sees less delay than there is** [@rajula2026, p. 7-8]. The program at the start of this lesson escapes that because it measures at every minute, and not only at the minute of the refresh. Yours is worth checking.

## When not to build
- **One model, one team, twenty features.** A table with two times, a tested query and a stored sample of what was served. That is Pedala today.
- **The average for the time of day already decides well.** Publish the average.
- **The definition changes every week.** You are still finding out what to ask. Freezing it early creates a catalogue of abandoned ideas.
- **The pain is something else.** If the teams are fighting over the definition, a new program moves the fight somewhere else. The conversation between Keiko and Tadeu comes first.
- **An incentive works better than a forecast.** Christine Fricker and Nicolas Gast show, in a model, that even in a perfectly balanced city some stations are left empty or full. And that asking riders to return bikes to the emptier of two stations cuts that share drastically, even if only some people agree [@fricker2016, p. 1 and 3]. A notice in the app and a small discount may be worth more than the best model.
- **The lorry does not follow the forecast.** The driver knows about the Thursday market and the gate that closes at six. If the route comes from experience, find out why before you improve a number that nobody follows. The person may know something that is missing from the table.

The last item answers the doubt that Damião wrote down. Keiko speaks for operations. Whoever drives the lorry at five in the morning, and whoever finds the station empty at the hospital door, know things that Keiko does not. An hour in the passenger seat costs less than any pace on the sheet.

# agora
## The sheet that fits on one page
Fill it in before you mention a tool. The middle column is Pedala's, invented. The one on the right says what an empty row usually costs.

| Row | Pedala | If left blank |
|---|---|---|
| Decision and lead time | where the lorry goes, 40 minutes from now | you optimise the current number |
| Key and quantity | station, 900 rows, 20 features | the sum comes out for 3 million people |
| Error limit, and *for when* | 2 bikes, when the lorry arrives | the limit serves the favourite option |
| Age at use | from 5 to 20 minutes | someone promises "15" |
| Two times per row | happened and arrived | training sees the future |
| What the data does not record | those who gave up; empty time | the forecast confirms itself |
| Plan B, with a ceiling on its use | average for the time of day, up to 20% of stations | plan B becomes normal |
| Who defines and who decides the target | Tadeu, Keiko; Celina | the definition changes a target in silence |
| What would change it | a second model, a fourth team | the platform comes before the need |

## Exercises, from recognition to qualifying level
::: exercicio 1. What age does the model see?
Runs happen every 8 minutes, and the journey takes 2. (a) Between what ages is the value at use? (b) Someone cuts the pace to 4 and, with more load, the journey now takes 7. Is it better?
:::
::: solucao
**(a)** Between 2 and 10 minutes. **(b)** Now it goes from 7 to 11. The minimum rose from 2 to 7, the maximum from 10 to 11, and the average went from 6 to 9. It got worse, with twice as many runs. This is the queue ageing what is in it. Without measuring the journey, the dashboard would celebrate a "pace of 4 minutes".
:::

::: exercicio 2. Input or label
Say whether each value goes into training as an **input**, as a **label** or as neither. The forecast was made at 8.20, for 9.00. (a) Reading from 8.10, stored at 8.12. (b) Correction of that reading, stored at 11.00. (c) Count at 9.00, stored at 9.01. (d) Count at 9.00, corrected the next day. (e) The rain that fell at 9.00, measured at 9.05.
:::
::: solucao
**(a)** Input: it happened and arrived before 8.20. **(b)** Neither. It was not visible, and it is not what you want to forecast. It serves to measure how wrong the sensor is. **(c)** Label, if there is nothing better. **(d)** Label, preferably: what you want to get right is the truth. **(e)** Neither, and it is the trap. At 8.20 only the *forecast* of rain existed. Training with the measured rain teaches the model to use a weather service that is never wrong.
:::

::: exercicio 3. The limit that brings the feature down
The journey takes 4 minutes, and the pace is 20. How often does the feature fall back to plan B if the age limit is (a) 24, (b) 15, (c) 3? Write the general formula.
:::
::: solucao
The age varies evenly between $d$ and $d + \Delta$, if requests arrive without any arrangement with the runs. The part above the limit $L$ is $\dfrac{d + \Delta - L}{\Delta}$, clipped between 0 and 1.

**(a)** $0$. **(b)** $(24 - 15)/20 = 45\%$. **(c)** $1$: the minimum age is 4, and no value passes. In (c), a faster pace does not help. It is the journey that has to shrink. The inequality $L < d$ is Rajula's condition for the permanent fall [@rajula2026, p. 4].
:::

::: exercicio 4. Hidden demand, by hand
Two stations, twelve hours of service. The one at the park had 60 pick-ups and was never empty. The one at the hospital had 24 and was empty for nine hours. (a) Which has more demand? (b) What may be wrong with your sum?
:::
::: solucao
**(a)** Park: 60 in 12 hours, 5 an hour. Hospital: 24 in 3 hours, 8 an hour, or 96 in the day. The hospital has more demand, and appeared with less than half.

**(b)** Three things. Demand changes during the day: if the three hours with bikes were those of the shift change, 8 an hour does not hold for the afternoon. Some of those who found no bike at the hospital may have walked to the park, and counting both adds the same person twice. And a broken bike counts as present. The rate is a much better start than the count, and it is still an estimate.
:::

::: exercicio 5. Prove what happens when a little is left over
In the lorry model, there are two stations with demand $D$ each and a fleet $S$, with $D < S < 2D$. One starts with $0 < x_0 \le S - D$. Show that, sharing out by pick-ups, it approaches $S - D$ and never goes beyond it.
:::
::: solucao
If the first has $x \le S - D$, the second has $S - x \ge D$, and $D$ leave from it. The rule gives the first $g(x) = \dfrac{S x}{x + D}$.

The points where $g(x) = x$, with $x > 0$, require $x + D = S$, that is, $x = S - D$. The function $g$ is increasing. If $0 < x < S - D$, then $x + D < S$, so $g(x) > x$; and, because it is increasing, $g(x) < g(S-D) = S - D$. The sequence grows and has a ceiling. So it converges, and the limit is a point with $g(x) = x$ greater than zero: it can only be $S - D$. $\blacksquare$

With $S = 16$ and $D = 10$, the limit is 6, the number the program showed. The second station has everything it needs, and the first absorbs **all** the shortage. The system improves at the start, and it is that improvement that convinces the room it is working.
:::

::: exercicio 6. Write the message
Tadeu learned from the dashboard that the target kept Keiko's definition. He writes in the general channel: "Good to know the platform has already picked a side". Write your reply, in up to six lines, and say where you would send it.
:::
::: solucao
One version, as a direct message, with a line in the channel so that the question does not go unanswered: "Tadeu, you should have heard this from me before the dashboard. My mistake. The decision was Celina's and applies to the *target*, because the 5% was agreed with that sum. Your number stays, with your name on it, and it is the one the app uses. I have fifteen minutes today at 3 pm to see what it lacks. What did I miss about your side?"

In the channel: "I have spoken to Tadeu. There are two measures, both stay, and the page with the definition of each is here."

**How to mark it, out of ten:** owns what is yours, without a long explanation (2); says who decided and why, without hiding behind the director (2); shows what he keeps (2); asks a real question (2); picks the right channel for each part (2). Anyone who answers irony with irony, or writes for the audience, loses three points. The simplest explanation is that he was taken by surprise, and that is what happened.
:::

::: exercicio 7. Qualifying level: the buses of Vale do Sereno
The fictional city of Vale do Sereno wants a feature platform to forecast how full its buses are and to send extra ones. You have one page for your recommendation, and these facts:

1. There are 180 bus routes. The supplier proposes a continuous stream for 60 thousand a month. A five-minute batch would cost 11 thousand.
2. An extra bus takes 35 minutes to enter service.
3. Occupancy comes from the turnstile. Whoever cannot get on does not pass through it.
4. In the test, the model was wrong by 6 passengers on average, and the average for the time of day by 7. In use, over a month, the model was wrong by 11.
5. The team built the training set by querying the current occupancy table, which is corrected every night.
6. Two residents' associations in the north of the city complain of full buses. The dashboard shows the north with "normal" average occupancy.
7. The city's transport secretary announced the platform in an interview. The election is nine months away.
8. The company that runs the buses is paid per passenger carried. It maintains the turnstile table.
:::
::: solucao
**More than one recommendation can be defended.** These are the points a good page faces.

*The pace is the least important part.* With 35 minutes until the bus enters service, almost all the error comes from the future. Paying 49 thousand more for minutes of freshness does not change the decision. It is worth showing the sum with the root of the age and saying that it assumes a walk with no trend, which a bus at the peak does not follow.

*Fact 5 explains a good part of fact 4.* Training saw the table corrected at night; use sees the table of the moment. From 6 to 11 is the price of leakage, or part of it. Redoing the test with two times comes **before** buying anything. Notice too that, at 7, the average for the time of day beats the model in real life.

*Facts 3 and 6 are the same fact.* The turnstile does not see who was left at the stop. The "normal" occupancy in the north may be a bus that arrives full and drives past. The missing signal is the time at maximum occupancy, or the bus that passed without stopping. A count on the pavement, at ten stops, for a week, settles the doubt for little money.

*Fact 8 calls for care without accusation.* The company earns per passenger counted and maintains the count. That is an interest, and not proof of anything. The way out is in the design: a second independent source and a written rule for corrections, with a record of who changed what.

*Fact 7 is part of the problem.* The secretary put his name to it. A recommendation that only says "no" leaves him no way out, and he will defend the purchase. Offer something he can show in ninety days: the count in the north and the first extra buses decided by it. It is better for the residents and better for him. Tell him and the technical team the same sum.

**One possible defence:** do not contract the platform now; repair the history; use the average for the time of day with an alert for maximum occupancy; count on the pavement; review in ninety days, with the buying criterion already written. **Another possible defence:** contract the 11-thousand batch, if the city's team has nobody to maintain the history, with an exit clause.

**How to mark it, out of twenty.** Links lead time to pace (3). Finds the leakage and redoes the comparison before deciding (4). Links the turnstile to the complaint from the north (4). Deals with the company's interest without accusing and with a control (3). Gives the secretary an honest way out (3). Says what would change the recommendation, with a date (3). Anyone who draws the platform in the first half of the page loses five points.

**Read as a principal**, the page is assessed on facts 3, 4 and 5. **Read as a director**, on facts 6, 7 and 8. Whoever wants both posts needs both halves.
:::

## A small piece of research that fits in one semester
**Question.** In forecasting bike availability, how much of the error comes from the age of the value and how much from the horizon?

**Why it is worth doing.** The sums in this lesson say that the horizon dominates, and they assume a random walk. The morning peak is not one.

**Data.** Many cities publish the state of their stations, minute by minute, in an open format. Keep six weeks of one city, with the time reported and the time at which you received it. The second is what almost nobody keeps.

**Method.** For each station, delay the value on purpose by 0, 5, 10, 15 and 30 minutes and forecast 10, 40 and 90 minutes ahead. Use two rules: repeat the last value, and add to it the average variation for the time of day. Analyse peak and off-peak separately. Train on the first four weeks and test on the last two.

**Threats to validity.** One city is one case. Days in a row resemble each other, and treating them as independent gives intervals that are too narrow; resample whole days. The operator already moves bikes, and part of what you forecast is their decision. Empty stations need separate treatment, or the study repeats the fault that this lesson criticises.

# lembrar
## What is firm and what is a choice
**Proved, under assumptions:** in a random walk, the error grows with the root of the age. The best use of a late value is to learn from it late. An age limit shorter than the journey is never met. In scarcity, sharing out by what was served confirms any split.

**Measured, with limits:** a modest sum beat models in one bike study, up to half an hour ahead. Less delay does not always improve the forecast. Data leakage appeared in 17 fields of science. Consistent processes that can be corrected are related to decisions seen as fair.

**A choice, with an owner:** how much being wrong hurts, who waits longer, what *short* means, who pays for what others will use. No formula in this lesson answers those four. They show the price of each answer.

## Open questions
**What is a minute of freshness worth?** The study by Lu Yi and colleagues ends without that answer for the application [@yi2026, p. 5], and the one by Wooders and colleagues estimates it from the observed error [@wooders2023, p. 1]. *How to investigate:* delay a feature on purpose, for a random part of the decisions, and measure the result of the decision. *Threat:* delaying on purpose harms someone; start where the harm is small and tell those who operate.

**In what order should repairs go?** With five features down there are 120 possible orders, and trying them all is still feasible. With twenty, it is not. And the study itself shows that, once the time to plan is added, the average gain turned negative in nine of twelve settings [@yi2026b, p. 1]. *How to investigate:* measure when a fixed order, written beforehand, is already enough. *Threat:* real outages bring down features that depend on one another.

**How do you evaluate when the answer is slow to come?** Shreya Shankar, Bernease Herman and Aditya Parameswaran show, with taxi rides, that late and incomplete labels make the measure of accuracy tell another story [@shankar2022b, p. 1-3]. For bikes, the label arrives in forty minutes. For credit, in months. *How to investigate:* simulate the delay on a complete dataset and see when the alarm rings too late.

**How do you estimate who gave up when stations are neighbours?** The model by Paul and colleagues assumes a form for the decision to walk [@paul2023, p. 3]. *How to investigate:* emptying stations at random is not acceptable; use stations closed for building work as a natural experiment. *Threat:* the work also changes the street.

**Does reuse happen?** The figures on many teams using the same features come from very large companies, told by them. In this search we did not find an independent study that measured how many features on a platform are used by more than one model, or who paid for it. *How to investigate:* five organisations, a year's record of reads and interviews with those who created and those who used.

## What to take to a panel
- *"The business wants real time."* Ask for the decision, the lead time and how much being wrong hurts. Show how much of the error comes from the future.
- *"What pace?"* Answer with the age at use, from minimum to maximum, and not with the clock of the run.
- *"Which value do you train with?"* Seen in the input, corrected in the label.
- *"What if it stops?"* Age limit, plan B, a ceiling on the use of plan B, and who gets the warning.
- *"Is your data right?"* Say what it does not record and who disappears in it.
- *"Two areas, two definitions?"* What each would lose. Two names, two owners, and the target goes back to whoever agreed it.
- *"Would you build the platform?"* How many readers, which of the four promises hurts, from what number it pays.

## For Monday
1. Choose a feature and write down its minimum and maximum age at use. If you do not know, you have found the first task.
2. Run the training query with one clock and with two. Count how many rows change.
3. Ask someone who operates: "when this number is wrong, how do you notice?".
4. List the cases that never reach your table. Choose one and invent a cheap way of counting it.
5. Find a definition that changes someone's target. Find out whether that person knows.

To practise the case with another person and receive a mark, use [aula:treino]. The next case, about copies that have to match to the penny, is [aula:sdcontrato].
