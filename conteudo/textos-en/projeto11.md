# ideia
## A pipeline with a target is an agreement about who decides
The first pass delivered a program that releases bit by bit, measures and rolls back. Now look at it as the person who will answer for it at 2 pm on a Tuesday. The program holds a decision somebody took earlier: at what measurement the new version loses the right to carry on.

::: definicao Wave rule
A **reading** is what the dashboard says about a version in one window: how many requests it served and how many failed. A **wave rule** takes the reading and returns one of three actions: *go on* to the next share, *wait* at the same share or *roll back* to the previous version. A **pipeline** is the rule applied in sequence, until it releases, rolls back or calls a person.
:::

The three actions look self-evident. What is hardly ever written down is the ground between them. What does the rule do when the reading is too weak to decide? And when no reading arrives at all? This lesson shows that those two cases weigh the most, and that they are where the conversation between people gets hard.

## Two uses of the canary that need different yardsticks
The same word covers two jobs.

**Finding a disaster.** For that, few people and little time are enough. Google's chapter on canaries says that a basic evaluation does not need a large population to find the critical conditions. It also says that stopping after a handful of queries gives no useful signal when requests are varied [@canario2018].

**Giving evidence that the version is good.** Here size rules. Uber describes a system that does both with separate parts: one watches the metric all the time, in order to stop; the other decides when to raise the share, according to the sample needed to see a fault [@zhao2019, p. 1, 2]. Microsoft's system for Azure splits by time. A fast part looks at one hour before and after each release; a slow part looks at thirty days [@gandalf2020, p. 390]. The reason is in one of the authors' examples: a failure that only appeared more than 32 hours later [@gandalf2020, p. 392].

People who ask "release it, the canary passed" usually have the first use in hand and the second in the sentence. [aula:gateonda] teaches how to write the criteria for each. This project puts both in one machine, with people around it.

## The Tuesday this lesson follows
Banco Alameda, which is fictional, has a thousand statement requests a minute. Every number here is invented. Four people appear.

- **Iara** commands the release, as in the first pass.
- **Otávio** looks after the product. At 2 pm a notice goes out to 400,000 customers: "your statement now shows fees by type". He promised that time to the department that answers complaints.
- **Nilo** is on call. He knows more than anyone about the metrics collector, the program that counts each version's requests.
- **Selma** runs the bank's channels. She does not follow the wave; she will receive the news.

At 1 pm, the new version comes in with 5% of the requests. It has a fault nobody knows about: it fails on one request in every 200, on accounts with many entries. At 1.10 pm, the dashboard shows **one** failure in 500.

```svg alt="Timeline from one o'clock to twenty past two with eight moments: wave starts, pause, dashboard goes mute, move to 25 per cent, release to all, Nilo's doubt, warning and rollback" legenda="Read from top to bottom. Purple: the dashboard has no voice. Red: the pipeline moved on without evidence. The 17 minutes between 1.55 and 2.12 pm are the subject of the second half of the lesson."
<svg viewBox="0 0 400 392" font-family="system-ui"><rect width="400" height="392" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">The Tuesday, in eight moments</text><path d="M104 58V366" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="104" cy="62" r="8" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="88" y="67" font-size="15" fill="#a9b7c6" text-anchor="end">1.00 pm</text><text x="124" y="67" font-size="15" fill="#e6edf3" text-anchor="start">5% wave starts</text><circle cx="104" cy="105" r="8" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="88" y="110" font-size="15" fill="#a9b7c6" text-anchor="end">1.10 pm</text><text x="124" y="110" font-size="15" fill="#e6edf3" text-anchor="start">1 failure in 500: pause</text><circle cx="104" cy="148" r="8" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="88" y="153" font-size="15" fill="#a9b7c6" text-anchor="end">1.20 pm</text><text x="124" y="153" font-size="15" fill="#e6edf3" text-anchor="start">restart, dashboard goes mute</text><circle cx="104" cy="191" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="88" y="196" font-size="15" fill="#a9b7c6" text-anchor="end">1.30 pm</text><text x="124" y="196" font-size="15" fill="#e6edf3" text-anchor="start">reads 0.0, goes to 25%</text><circle cx="104" cy="234" r="8" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="88" y="239" font-size="15" fill="#a9b7c6" text-anchor="end">1.40 pm</text><text x="124" y="239" font-size="15" fill="#e6edf3" text-anchor="start">reads 0.0, releases to all</text><circle cx="104" cy="277" r="8" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="88" y="282" font-size="15" fill="#a9b7c6" text-anchor="end">1.55 pm</text><text x="124" y="282" font-size="15" fill="#e6edf3" text-anchor="start">Nilo sees the empty column</text><circle cx="104" cy="320" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="88" y="325" font-size="15" fill="#a9b7c6" text-anchor="end">2.12 pm</text><text x="124" y="325" font-size="15" fill="#e6edf3" text-anchor="start">Nilo speaks up</text><circle cx="104" cy="363" r="8" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="88" y="368" font-size="15" fill="#a9b7c6" text-anchor="end">2.20 pm</text><text x="124" y="368" font-size="15" fill="#e6edf3" text-anchor="start">rollback complete</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M104 62V363"/></circle></svg>
```

Notice what has not happened yet. Nobody has made a mistake. There is a weak measurement, a fixed hour and people who answer for different things. The rest of the lesson is what each of them does with that.

# imagine
The performance for fifteen people gets one thing right that the phrase "release bit by bit" loses: there is somebody in the room with the authority to stop, and everybody knows what the signal is.

It misleads in two ways. Fifteen people in the stalls react, and their silence says something. On a dashboard, silence may mean that all is well or that the microphone has failed. The second difference is that a bad scene ends when the curtain falls. A faulty version may have written data, sent notices or debited accounts, and closing the curtain undoes none of that.

The analogy also hides who chose the time of the premiere. In a theatre, the person who sets the date and the person who holds the old script tend to talk every day. In a company, they may sit in two different directorates.

# preveja
## A sound version is stopped in one window out of five
In the first-pass program, the failure comes at a fixed interval, so that the output is always the same. In a real service it comes by chance. Before you run it, take a guess: a version as good as the old one, with one failure in every 2,000 requests, is stopped by the rule in what part of the 500-request windows? And is one with a failure in every 50 always sent back?

```python rodar
from math import comb


def chance(failures, requests, rate):
    ways = comb(requests, failures)
    fine = requests - failures
    return ways * rate**failures * (1 - rate) ** fine


REQUESTS = 500
print("one failure in  go on   pause    back")
for one_in in (2000, 1000, 300, 200, 100, 50):
    weights = [chance(k, REQUESTS, 1 / one_in) for k in range(8)]
    go_on = weights[0]
    pause = sum(weights[1:])
    back = 1 - go_on - pause
    print(f"{one_in:14}  {go_on:6.1%}  {pause:6.1%}  {back:6.1%}")
```

The sound version is paused in 22% of the windows. If the team releases every day, that is one pause a week for no reason. And the bad version from the first pass, which always went back there, goes back at the first attempt only 78% of the time. Otherwise, it stays on hold. Chance was missing from the short program, and it changes the whole conversation.

Now read the row for 200, which is Otávio's version. In 91% of windows it pauses, and it hardly ever goes back on its own. **The pause is the most common answer from this pipeline**, for good versions and bad ones. It is the action nobody rehearsed.

The sum assumes independent requests and a single rate. Real failures come in clusters, because the same person tries again. That makes both sides worse: more pauses through bad luck and less information per failure.

## The service alarm does not see the canary
Another prediction that tends to fail: "if there is a problem, the general alarm will go off". With 5% on the version that fails one time in 50 and the rest on the old one, the rate for the whole service is $0.05 \times 2\% + 0.95 \times 0.05\% = 0.1475\%$. Divided by the budget of 0.1%, that gives a burn rate of 1.5. The 14.4 alarm stays quiet.

The figure 14.4 also has an owner and a context. In Google's book, it is the rate that spends 2% of a thirty-day budget in one hour, and it comes with a short window of five minutes [@alertslo]. The first pass used it on ten-minute windows and on a share of the traffic. That is a choice made by this lesson, and not a recommendation from the book. The same chapter warns that, with few requests, a single failure already produces an enormous rate [@alertslo]. The metric **split by version** is what makes the canary exist. Remember that: it is the part that is going to fall.

## Do the people who caused it speak first?
The third prediction is about people. Many assume that whoever touched something will be the quickest to warn, because they know where to look.

ChongWoo Park tested something close to this in an experiment for his thesis. Business students read a case about a troubled technology project and said whether they would tell their manager. When the fault belonged to an outside supplier, willingness to tell was **higher** than when the fault was the person's own. A tight deadline also pushed towards telling, by an indirect route: the person felt more strongly that it ought to be reported [@park2007, p. 72].

This is paper and intention, not behaviour, as the author himself says [@park2007, p. 74]. Even so, the useful reading for an on-call rota is uncomfortable: **the person closest to the cause has the most information and the most reason to wait.** A process that depends on that person overcoming their own fear was badly designed.

# rodar
## 1.10 pm: one failure in five hundred neither accuses nor clears
The pipeline paused. Otávio looks at the dashboard and says: "one failure in 500? The old version fails too. Are we going to stop the bank because of **one**?"

Iara replies: "I can't tell you it is good either."

They are both right, and it is possible to measure how right. Compare two stories. In the first, the new version is the same as the old: one failure in 2,000. In the second, it is ten times worse: one in 200. For each number of failures, divide the chance of seeing it in the second story by the chance of seeing it in the first. That number is the **balance**. Close to 1, the data prefer neither.

```python rodar
SOUND, BAD = 1 / 2000, 1 / 200


def balance(failures, requests):
    fine = requests - failures
    per_fine = (1 - BAD) / (1 - SOUND)
    return (BAD / SOUND) ** failures * per_fine**fine


for failures in range(4):
    print(failures, "in 500 ->", round(balance(failures, 500), 2))


def fate(rate, minutes, per_minute=50):
    alive, bad, sound = {1: 1.0}, 0.0, 0.0
    for n in range(501, 501 + minutes * per_minute):
        fresh = {}
        for failures, weight in alive.items():
            for plus, p in ((1, rate), (0, 1 - rate)):
                k, q = failures + plus, weight * p
                ratio = balance(k, n)
                if ratio >= 20:
                    bad += q
                elif ratio <= 1 / 20:
                    sound += q
                else:
                    fresh[k] = fresh.get(k, 0) + q
        alive = fresh
    return bad, sound, 1 - bad - sound


print("wait     version      back   go on   no answer")
for minutes in (10, 20, 30):
    for name, rate in (("sound", SOUND), ("faulty", BAD)):
        r, s, d = fate(rate, minutes)
        print(f"{minutes} min   {name:10}  {r:6.0%}  {s:6.0%}  {d:6.0%}")
```

One failure in 500 gives 1.05. **The 1.10 pm window said nothing.** Neither for Otávio nor for Iara. Two failures would already give 10, and none would give 0.1.

The second part of the program answers the question that settles the conversation: how much does it cost to know? It keeps the share at 5% and weighs each new request. With the balance at 20, roll back; at 1/20, go on. In another twenty minutes, a sound version is released in 71% of cases, and the faulty one is caught in 85%. In thirty minutes, it is 90% and 92%. The calculation adds up every possible path, with no random draws. The guarantee behind the cut at 20 is proved in [aula:gateonda]: however many times you look, a sound version is accused at most 5% of the time. Netflix uses a more general relative of this idea in its canaries [@lindon2022, p. 1, 2].

### The interests, before the answer
**Otávio** has a promise with a time on it. If the notice goes out at 2 pm and the new statement is not there, the call centre hears from people who looked and did not find it. He also remembers earlier pauses, and one in five was for nothing. His impatience is, in part, **correct information about the pipeline**.

**Iara** answers for the target. She knows the pause is weak, but she is the one who wrote it. If she overrides it the first time it is inconvenient, the rule ceases to exist.

| route | in favour | what is lost |
|---|---|---|
| move to 25% now | Otávio's time; evidence arrives five times faster | if this is the bad version, each minute goes from 50 to 250 people exposed |
| stay at 5% until 1.40 pm and decide by the balance | each side knows what would change its mind | half an hour of slack, and a 4% to 8% chance of getting there with no answer |
| roll back now | nobody else exposed | a day; and the team learns that a pause means defeat |

The first two can be defended. Speeding up with 250 people a minute may be the best choice in a service that only reads data and rolls back in seconds. Iara picks the second because the bank's rollback takes eight minutes, and half an hour still fits before 2 pm.

What moves the conversation along is her sentence: "Otávio, you are right about the failure. It proves nothing. I need half an hour for it to prove something. If the balance has not decided by 1.40, can you move the notice to 3 pm?" He rings the people who send it. He can.

Notice the price. A 3 pm notice reaches people as they leave work, and the call centre will need two extra people in the late afternoon. Otávio pays that bill, and Iara says so out loud to Selma, so that it does not look like his delay.

Research on haste in software supports both sides of the table. Miikka Kuutila and colleagues gathered 102 papers. Most of the good-quality studies report **more** productivity and **less** quality under time pressure [@kuutila2020, p. 1]. Haste works, in the short run. The bill arrives as skipped reviews and tests. And the authors point out that results showing no effect may have gone unpublished [@kuutila2020, p. 48].

## 1.20 pm: the repair that silenced the dashboard
While the balance moves, Nilo works through a task on the list: he restarts the metrics collector, which is using too much memory. The collector comes back without the new version's label. That version's requests are no longer counted.

The dashboard starts to show **new version: 0.0**. The line from the first pass explains why: `c["failures"] / max(c["total"], 1)`. The `max` was put there to avoid dividing by zero. With zero requests counted, the sum gives zero failure. **Silence became identical to health.**

At 1.30 pm the pipeline reads 0.0 and moves to 25%. At 1.40 pm it reads 0.0 again and releases to everyone. Iara sees the zeros and reads what she expected to read: it decided in Otávio's favour. The notice goes out at 2 pm.

At 1.55 pm, Nilo notices that the dashboard does not show *how many* requests the new version served. He thinks: "was that me?" He decides to make sure before he speaks. He warns at 2.12 pm. The rollback finishes at 2.20 pm.

## What each delay cost
```python rodar
ONE_IN = 200
PER_MINUTE = 1000


def failures(stretches):
    requests = sum(m * PER_MINUTE * f / 100 for m, f in stretches)
    return requests / ONE_IN


# (minutes, share in %)
happened = [(30, 5), (10, 25), (40, 100)]
spoke_earlier = [(30, 5), (10, 25), (23, 100)]
silence_stops = [(30, 5)]
print("as it happened:", failures(happened))
print("with the warning at 1.55 pm:", failures(spoke_earlier))
print("if silence had stopped the wave:", failures(silence_stops))
```

There were 220 failed requests. Had Nilo spoken at 1.55 pm, there would have been 135. Had the pipeline treated silence as a reason to wait, there would have been 7 or 8.

```svg alt="Three bars: 220 failures as it happened, 135 with the warning at 1.55 pm and 7.5 if silence paused the wave" legenda="What hesitation cost is the gap between the first and second bars. What the rule cost is the gap between the first and third."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Failed requests, in three versions</text><text x="20" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">as it happened</text><rect x="20" y="72" width="300" height="26" rx="4" fill="#fb8b8b"/><text x="328.0" y="91" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">220</text><text x="20" y="128" font-size="15" fill="#a9b7c6" text-anchor="start">warning at 1.55 pm</text><rect x="20" y="136" width="184" height="26" rx="4" fill="#facc15"/><text x="212.0909090909091" y="155" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">135</text><text x="20" y="192" font-size="15" fill="#a9b7c6" text-anchor="start">silence pauses the wave</text><rect x="20" y="200" width="10" height="26" rx="4" fill="#34d399"/><text x="38.22727272727273" y="219" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">7.5</text></svg>
```

Read the two differences together. The 17 minutes of hesitation cost 85 failures. The rule that mistook silence for health cost more than 200, and it had been written months before, in nobody's name. In tomorrow's meeting, only one of the two has a face.

# linhas
## The pipeline needs a fourth reading: the one that did not arrive
The repair is not to swap the `max`. It is to admit that a value was missing from the sum.

::: definicao Mute reading
A reading is **mute** when the dashboard counted far fewer requests than the share should receive. With 10,000 requests in the window and 5% on the new version, about 500 are expected. If zero came, or 40, the reading does not say the version is good. It says nobody is looking.
:::

The old rule treated mute as good. The new one treats it as weak: it waits, and calls a person if patience runs out.

```svg alt="Four readings on the left linked to actions on the right: good goes on, weak waits, bad rolls back, mute waits; a dashed line links mute to go on" legenda="The dashed line is the fault in the old rule. Two different readings call for the same wait, for different reasons: the weak one needs time, and the mute one needs a person."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="90" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle">reading</text><text x="300" y="28" font-size="16" fill="#a9b7c6" text-anchor="middle">action</text><rect x="30" y="44" width="120" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="90" y="71" font-size="17" fill="#e6edf3" text-anchor="middle">good</text><path d="M152 65H226" stroke="#34d399" stroke-width="2.5"/><path d="M224 58l12 7-12 7z" fill="#34d399"/><rect x="240" y="44" width="120" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="71" font-size="17" fill="#e6edf3" text-anchor="middle">go on</text><rect x="30" y="106" width="120" height="42" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="90" y="133" font-size="17" fill="#e6edf3" text-anchor="middle">weak</text><path d="M152 127H226" stroke="#facc15" stroke-width="2.5"/><path d="M224 120l12 7-12 7z" fill="#facc15"/><rect x="240" y="106" width="120" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="133" font-size="17" fill="#e6edf3" text-anchor="middle">wait</text><rect x="30" y="168" width="120" height="42" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="90" y="195" font-size="17" fill="#e6edf3" text-anchor="middle">bad</text><path d="M152 189H226" stroke="#fb8b8b" stroke-width="2.5"/><path d="M224 182l12 7-12 7z" fill="#fb8b8b"/><rect x="240" y="168" width="120" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="195" font-size="17" fill="#e6edf3" text-anchor="middle">roll back</text><rect x="30" y="230" width="120" height="42" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="90" y="257" font-size="17" fill="#e6edf3" text-anchor="middle">mute</text><path d="M152 251H226" stroke="#c084fc" stroke-width="2.5"/><path d="M224 244l12 7-12 7z" fill="#c084fc"/><rect x="240" y="230" width="120" height="42" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="257" font-size="17" fill="#e6edf3" text-anchor="middle">wait</text><path d="M152 257C190 257 186 78 226 70" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5" fill="none"/><path d="M222 63l14 5-11 9z" fill="#fb8b8b"/><text x="200" y="291" font-size="15" fill="#fb8b8b" text-anchor="middle">dashed: what max(total, 1) was doing</text></svg>
```

Does that work in **every** order in which readings can arrive? With four possible readings and three waves, it can be checked one by one.

```python rodar
from itertools import product

READINGS = ("good", "weak", "bad", "mute")
WAVES, PATIENCE = 3, 2


def old(reading):
    as_zero = {"mute": "good"}
    reading = as_zero.get(reading, reading)
    actions = {"good": "go on", "bad": "back"}
    return actions.get(reading, "wait")


def new(reading):
    actions = {"good": "go on", "bad": "back"}
    return actions.get(reading, "wait")


def pipeline(rule, story):
    wave, waits, evidence = 0, 0, []
    for reading in story:
        action = rule(reading)
        if action == "back":
            return "rolled back", evidence
        if action == "wait":
            waits += 1
            if waits > PATIENCE:
                return "called a person", evidence
            continue
        evidence.append(reading)
        wave, waits = wave + 1, 0
        if wave == WAVES:
            return "released", evidence
    return "under way", evidence


def examine(rule):
    ends, faults = {}, []
    for size in range(1, 7):
        for story in product(READINGS, repeat=size):
            end, evidence = pipeline(rule, story)
            if size == 6:
                ends[end] = ends.get(end, 0) + 1
            if end == "released" and set(evidence) != {"good"}:
                faults.append(story)
    return dict(sorted(ends.items())), faults


for name, rule in (("old", old), ("new", new)):
    ends, faults = examine(rule)
    print(name, ends)
    print("  released without evidence:", len(faults), faults[:1])
```

The old rule releases without evidence in 1,295 of the stories of up to six readings, and the program shows the shortest: two good waves and a mute one. A team that tested "all good", "all bad" and "all weak" would never see it. The new rule releases without evidence in none. The price is alongside: among the six-reading stories, it calls a person in 800, and the old rule in 130. Somebody is going to receive those calls. We shall come back to that.

The program examined stories of up to six readings. The proof holds for any length.

::: teorema No evidence, no release
Take a pipeline with $K$ waves and patience $P$, which goes on only with a good reading, rolls back on a bad one, waits on a weak or mute one, and calls a person at wait number $P+1$ in the same wave. Then: (a) if it releases, each of the $K$ waves had a good reading, and no bad reading arrived before that; (b) every story ends in at most $K(P+1)$ readings.
:::

::: demonstracao
**(a)** Claim that, while the pipeline runs, the number of waves completed equals the number of good readings received. At the start, both are zero. A good reading adds one to both. A weak or mute one changes neither. A bad one ends the pipeline without releasing. So the equality holds at every step. Releasing requires $K$ completed waves, hence $K$ good readings, one in each wave. And if a bad one had arrived, the pipeline would already have stopped.

**(b)** A wave holds at most $P$ waits before a reading that ends it: the good one, the bad one or wait number $P+1$, which calls a person. That is at most $P+1$ readings per wave, and there are $K$ waves.
:::

With three waves and patience two, that is at most nine readings, or an hour and a half. It is a number Otávio can use to set the time of the notice.

::: limite What the proof assumes
That a "good" reading deserves the name, meaning that there are enough requests for it to weigh something, as with the balance in the section "Watch it run". That the count of expected requests does not go through the same collector that may fall silent. And that the pipeline's own clock keeps ticking: if the pipeline itself stops, no reading arrives, not even the mute one.
:::

The second assumption is the one most readily broken. In the June 2025 incident, Google Cloud reported that it took about an hour to publish the first notice, because the status page also depended on what had gone down. And that customers whose monitoring ran in there were left with no signal [@gcp2025].

## The rollback is a second program, with faults of its own
The section on fixing forward or rolling back, in [aula:esteira], deals with data: the old version has to read what the new one wrote. There is another side. **A rollback is a change**, and deserves the same questions as the way out.

The most expensive case we know of is in an order by the United States Securities and Exchange Commission, the SEC, against the broker Knight. The new code was placed on eight servers over several days. One person failed to copy it to one of them, and nobody checked. The new code also reused an old flag, which in earlier times had switched on a retired function [@sec2013, p. 5, 6]. On 1 August 2012, the eighth server woke that function and began to send orders without stopping.

Then came the rollback. Without knowing the cause, the team removed the new code from the seven servers where it was **right**. The flag stayed on, and the seven began to do what the eighth was doing [@sec2013, p. 8]. In about 45 minutes, there were more than 4 million executions and a loss of over 460 million dollars [@sec2013, p. 2].

| question for the rollback | what the statement project answered |
|---|---|
| To which exact version, by image digest? | to the previous one we stored, and not to `stable` |
| What else changed with it: flag, configuration, table? | nothing; the service only reads |
| How long does it take, measured in a rehearsal? | eight minutes, measured on a quiet day |
| How do we know it worked? | the new version's request count falls to zero **and** the old one's rises |
| Who may press it without asking? | whoever is in command; nobody needs permission to roll back |

The fourth row uses the lesson of the mute dashboard: "zero requests on the new version" is good news only when the other column has grown.

## Five per cent of what?
The balancer in the lesson chooses by request number. For a statement, that makes the same person see the new version, the old one and the new one again. The usual way is to choose by account, so that each person stays on the same side.

That creates another problem. That Tuesday's fault hit accounts with many entries. Suppose 30 such accounts are active in a window. With 5% of accounts in the canary, the chance that none of them is there is $0.95^{30} \approx 21\%$. One window in five would have a perfect reading, because the new version did not meet the people it harms.

It happened that way, on another scale, at Google. The change that brought services down on 12 June 2025 had been through the regional rollout. But the faulty path only ran with a kind of policy that did not yet exist, and the whole rollout went by without exercising it [@gcp2025]. **A wave protects against what it meets.** Before choosing the share, list the kinds of case you fear and ask how many of each appear in the first window. If the answer is "hardly any", put some there on purpose, for instance with test accounts.

# quebre
## Three companies where the wave did not protect
The accounts come from the companies themselves or from those who supervise them. They tell what was investigated and admitted, and not everything that happened.

| case | was there a wave? | where the fault got through |
|---|---|---|
| Google Cloud, 2025 | yes, for the program | the path never ran during the wave; the data that woke it spread around the world in seconds [@gcp2025] |
| Cloudflare, 2019 | yes, for software; not for protection rules | the procedure allowed rules to go worldwide at once, even without an emergency [@cloudflare2019] |
| Knight, 2012 | yes, across successive servers | one server was missed, and nothing checked the whole set [@sec2013, p. 6] |

In all three there was a good practice with an exception beside it. Cloudflare's exception had its reasons: rules against attacks need to arrive quickly. The account says that, up to the release, every step was done as the procedure required, and it lists the procedure itself among the causes [@cloudflare2019]. That is the question for your pipeline: **what kind of change comes in without going through the wave, and who decided that?** Configuration, rules, reference data and urgent fixes are the usual suspects.

One detail at Knight links this subject to the next. Before the market opened, an internal system sent 97 automatic messages to a group of staff, with a clue to the error. They had not been designed as alerts, and in general nobody read them [@sec2013, p. 6]. The bad news arrived early. There was nobody whose job it was to hear it.

## 1.55 pm: the bad news is 17 minutes late
Go back to Nilo. He saw the empty column and thought it was him. He had to restart the collector; it was on the list; nobody said a wave was in progress. The week before, somebody had asked in public "who touched this?" over far less.

What did he do in those 17 minutes? He looked up the time of the restart in the log, tried to put the label back, wrote two messages and deleted them. None of that is carelessness. He wanted to arrive with the problem and the solution.

The instinct has grounds. Leslie John, Hayley Blunden and Heidi Liu ran eleven experiments and found that people who receive bad news like the person who brings it less, even when that person is not to blame. The effect shrinks when the messenger's good intentions are clear [@john2019]. [aula:mamensageiro] treats this in depth. What matters here is the on-call version: **speaking up costs the person who speaks, and the benefit goes to people who will never know his name.**

The 2.12 pm message said: "I think the collector may have a problem, I'm looking". Iara took three minutes to understand that it called for action. Compare it with a form that fits into one minute and demands no certainty:

- **What I see:** "the dashboard has not counted requests for the new version since 1.20 pm."
- **What that changes:** "the zeros at 1.30 and 1.40 do not count. We released without evidence."
- **What I don't know:** "whether the version is bad."
- **What I ask, and by when:** "Iara, I propose we roll back now. Can you decide in two minutes?"
- **Where it comes from:** "I restarted the collector at 1.20 pm; it may be related."

The last line is the hardest to write, and it is at the end on purpose. It helps those who investigate. It is not a confession, and the warning cannot wait for it.

The listener's reply decides whether there will be a next warning. Iara wrote: "rolling back now. Thank you, that is what was missing. Will you stay on the line with me?" Not one question about the restart.

## The director asks for the name
On Wednesday, Selma reads the summary: 220 customers with an error, a notice promising something that was not live for part of the time, a full call centre. She asks Iara: "who restarted the collector?"

Do not assume cruelty. Selma is going to a meeting where people will ask her the same thing. A name looks like an answer, and "it was the system" sounds like evasion. Otávio disagrees with leaving it out: "if I miss a date, my name appears. Why does nobody have a name here?" **His objection is a good one**, and plenty of reviews that call themselves blameless deserve to hear it.

| Iara's reply | in favour | what is lost |
|---|---|---|
| "It was Nilo; we have spoken" | quick, and Selma has something to say | next time, the restart will not be mentioned; and the `max` is still there |
| "We don't point at people here" | protects Nilo today | Selma is left without an answer and grows suspicious; Otávio sees double standards |
| "The person on call restarted it, as the list said. Five things allowed that to become 220 errors. Each repair has an owner and a date" | it answers, and puts names on what is still to come | it takes the work of finding the five; Selma may insist |

Iara picks the third. The text tells **what was done, in what order and with what information**, by each person's role. Names appear in the repairs:

1. The rule read missing data as health. *Repair: a mute reading waits. Owner: Iara, Friday.*
2. The dashboard showed a rate without a count. *Owner: Caio, Wednesday.*
3. It was possible to restart the collector during a wave. *Owner: Nilo, the 20th.*
4. The customer notice had a fixed time, and not a condition. *Owner: Otávio, next campaign.*
5. On-call duty in recent weeks fell on one person. *Owner: Iara, with human resources, by the 15th.*

Otávio reads item 4 and says: "that one's mine". It was the answer to his question. Answering for the future is also answering.

### What the research supports, and how far
**The outcome contaminates the judgement.** William Lea and colleagues showed three hospital cases to 212 people, with the same story and endings assigned at random. The worse the ending, the more responsible the people involved seemed, and the more participants chose punishment [@lea2025]. The effect is modest: from 2.99 to 3.25 on a five-point scale. Those with safety experience showed the same bias, to a lesser degree. Had the new version been sound that Tuesday, nobody would be asking who restarted the collector.

**The practice is defended by those who use it.** Google writes that a blameless review looks for the contributing causes, without accusing a person or a team, and assumes good intentions given the information available [@googlepm]. It is one company's account of itself.

**The evidence that it works is still weak.** A 2026 review gathered 36 just culture interventions in health services. It reports benefits, and asks for clearer definitions and better methods of implementation [@brown2026]. These are programmes with many parts at once. In this search we found no experiment that assigns technology teams at random to reviews with and without names.

**There is a limit that the word "blameless" hides.** Hiding a log, sabotage, harassment or deliberately repeating what everyone agreed to stop are not matters for an incident review. They have their own channel, with a right of defence: management, human resources, a whistleblowing line. Mixing the two spoils both. [aula:aposincidente] discusses that border.

## The rota that prepares the next incident
Item 5 remains. The program shows the last eight weeks.

```python rodar
from collections import Counter

weeks = ["Nilo", "Bia", "Nilo", "Rute", "Nilo", "Caio", "Nilo", "Edu"]
woken = {1: 2, 3: 1, 5: 3, 6: 1, 7: 2}

shifts = Counter(weeks)
nights = Counter()
for week, times in woken.items():
    nights[weeks[week - 1]] += times
for person, count in shifts.most_common():
    print(f"{person}: weeks {count}, nights {nights[person]}")
print(f"Nilo's share of the nights: {nights['Nilo'] / nights.total():.0%}")
```

Five people, with Nilo on half the weeks and eight of the nine interrupted nights. Nobody planned it. Each call about the collector went to the person who solved it in eight minutes, and the rota followed the calls.

What is known about this is narrower than it seems. A review found eight studies on being on call from home and sleep: the amount of sleep suffers, and the quality suffers in most of them. Hardly any separated nights with and without calls [@hall2017, p. 1]. In a Dutch survey with 157 people, fatigue went together with the **experience** of being on call, above all the strain of not knowing whether the phone will ring, and not with the number of hours [@ziebertz2015]. It is a snapshot of one moment, with people's own answers; it does not prove cause. But it moves the target: sharing out the weeks helps, and cutting needless calls helps too.

Remember the price of the new rule: it calls more people. If every mute reading wakes somebody at 3 am, we have swapped one fault for another. That is why waves only move during working hours, and a mute reading in the small hours waits for morning **with the old version live**.

**Iara's choice.** If Nilo comes off the rota for two months, collector problems will go from 8 to around 20 minutes, until the others learn. With the bad version live for everybody, that is 12 more minutes, or 60 failures on a day like that one. Keeping him is safer **this week** and riskier in all the others. She leaves Nilo with one week in five, like everyone else, puts Bia and Rute beside him on collector calls and tells Selma in writing: "for two months, slower repairs here. In return, three people will know how to do them".

As for the limit, Google recommends no more than 25% of time on call and treats compensation as part of the rota [@googleoncall]. That is the rule of one enormous company. [aula:capreal] redoes the sum for small teams. Standby pay, rest and working hours follow the law and the contract. In Brazil, precedent 428 of the Superior Labour Court says that carrying the phone is not enough to count as standby, and that being on a rota, waiting for the call during rest time, does count [@tst428]. Bráulio de Matos concludes, in a master's dissertation at UFRGS, that this figure alone cannot cope with today's connected work [@matos2018]. For your own case, talk to human resources or to a lawyer.

::: limite What these studies do not say
Almost all come from hospitals, from simulations on paper or from enormous companies talking about themselves. None measured a paused pipeline with a director in the room. The reading that joins them is this lesson's. Use it to put better questions to your team, and not to win an argument.
:::

# agora
## Exercises
::: exercicio 1. Who pays for the pause?
The team wants to change the rule: pause only with a burn rate above 2, instead of 1. The window has 500 requests. (a) How many failures become tolerated? (b) In what part of the windows does the sound version, with one failure in every 2,000, pause? (c) And in what part does the faulty one, with one in every 200, **fail** to pause? (d) Who gains and who loses from the change?
:::
::: solucao
(a) A burn rate of 2 is one failure in 500, so one failure is tolerated, and two pause. (b) The chance of two or more failures at a rate of 1/2,000 is $1 - 0.9995^{500} - 500 \times 0.0005 \times 0.9995^{499} \approx 2.6\%$. Before, it was 22%. (c) The chance of zero or one failure at a rate of 1/200 is $0.995^{500} + 500 \times 0.005 \times 0.995^{499} \approx 28.7\%$. Before, it was 8%. (d) Those with a date gain: needless pauses almost vanish. Those who use the statement when the version is bad lose: the chance of it reaching the 25% share more than triples. The rule became neither better nor worse. The cost changed hands, and the person who now bears it was not in the meeting.
:::

::: exercicio 2. Four readings
The share is 5% of 10,000 requests. Classify each reading as good, weak, bad or mute, with the balance at 20 and 1/20: (a) 510 requests, 0 failures; (b) 35 requests, 0 failures; (c) 1,600 accumulated requests, 1 failure; (d) 480 requests, 4 failures.
:::
::: solucao
(a) **Weak.** The balance gives about 0.1, and 1/20 is 0.05. Zero failures in 510 is not yet enough. (b) **Mute.** We expected 500. That there are zero failures does not matter. (c) The balance is $10 \times (0.995/0.9995)^{1599} \approx 0.007$: **good**. One failure does not prevent proof, when there are enough requests. (d) **Bad.** The balance passes 1,000. If you marked (b) as good, reread what happened at 1.30 pm.
:::

::: exercicio 3. Find the shortest bad story
A colleague proposes: "two mute readings in a row count as one good one, because the collector is always falling over, and we can't stop the bank for that". With three waves, give the shortest story in which this rule releases with no evidence at all. Then answer the colleague in two sentences.
:::
::: solucao
Six mute readings: each pair completes a wave, and the version reaches everyone without a single one of its requests having been counted. The rule is worse than the old one in one sense: now the carelessness is written down. To the colleague: "you are right that the collector falls over too often, and that holds everybody up. Let's repair the collector and, until then, count requests at the balancer as well, so that the wave does not depend on it". The first sentence recognises the real problem, and the second offers a way out that does not spend users' safety.
:::

::: exercicio 4. A share for those who matter
There are 30 accounts of the fragile kind active per window, and the choice is made by account. What share gives a 95% chance that at least one of them is in the canary? Say too why that is still not much.
:::
::: solucao
We want $1 - (1-f)^{30} \ge 0.95$, or $f \ge 1 - 0.05^{1/30} \approx 9.5\%$. With 5%, the chance is 79%. It is not much because **being** in the canary is not **failing** in the canary: if the fault appears in part of that account's visits, an account may pass clean. The cheapest way out is usually to include some test accounts of the fragile kind on purpose, and not to raise the share for everybody.
:::

::: exercicio 5. Write the warning (written answer)
You are on call. At 4.05 pm, you notice that the nightly backup has been empty for three days, and that you were the one who changed the folder path. You do not know whether anything was lost. Write the message to the team channel, in up to 80 words.
:::
::: solucao
One version: "The nightly backup has been empty since Monday. If we lost the database today, we would go back three days. I don't yet know whether anything needed it in that time. I propose running a manual copy now; it takes 40 minutes and slows queries down. Marta, may I start? I need an answer by 4.15 pm. Context: I changed the folder path on Monday. I'll report again at 4.50 pm, with whatever I have."

**Marking, from 0 to 5.** The fact and what it changes come in the first or second sentence (1). It separates what is known from what is not (1). It asks one person for a decision, with a time (1). It gives the clue to the cause in one line, without self-punishment and without hiding it (1). It sets the next report (1). Take one point off for opening with apologies: the team needs to act before it consoles.
:::

::: exercicio 6. Answer out loud (spoken answer)
Record up to 90 seconds. You are Iara. Selma asks "who was it?", and Otávio, beside her, says: "when it's me, there's a name". Answer them both.
:::
::: solucao
One route: "Selma, the person on call restarted the collector, as the list said. If I put somebody else there tomorrow, it happens again, because the pipeline read missing data as health. That already has a repair, and I own it, by Friday. Otávio, you're right: there are names here too. They are on every repair, with a date. What I won't do is put a name on the cause, because the cause is five things. If you find a sixth that depends on somebody having acted in bad faith, that is not for this meeting, and I'll take it to the right channel today. Selma, for your 3 pm meeting, the sentence is: 220 customers affected, an hour and twenty minutes, one repair on Friday that prevents a repeat."

**Marking, from 0 to 5.** Answers the question with what was done and by role, without dodging (1). Shows that swapping the person does not change the result (1). Recognises the fair part of Otávio's objection (1). Gives an owner and a date to what comes next (1). Hands Selma something she can repeat upwards (1). Take one point off for irony or jargon. If the answer says "it's everybody's fault", take off two: it is another way of saying nothing.
:::

::: exercicio 7. The service hardly anyone uses (qualifying level)
One department of the bank issues letters of credit: 300 requests a day. An error costs, on average, a day's work for two people, and the customer is a company. The product director wants the new version in five days, because of a contract. The head of operations wants "a month of canary". Propose the delivery, with numbers, and say what would make you change your mind.
:::
::: solucao
**The sum that defeats them both.** To tell one failure in 2,000 from one in 200, the balance needs about 660 requests **with no failure at all**, and more if there is one. With 25% of the traffic, that is 75 requests a day: nine days at best. In five days, with 375 requests, silence proves nothing. A month, with 2,250, would prove it, and would cost the contract.

**A defensible proposal.** Change the type of evidence. (1) Replay the last three months' requests on the new version, about 27,000, with no outside effect, and compare answer with answer: that covers differences in result for kinds of request that have already existed. (2) Go live for the team itself and two companies that have been told, for three days, with a person checking every letter before it is sent. (3) Open to everyone on the fifth day, keeping the check for requests above a certain value and for kinds with no past example. (4) Write down that, at 300 requests a day, the burn-rate alarm is no use: a single failure already sets it off. Replace it with investigating **every** failure.

Google's chapter on alerting suggests routes of the same kind for low-traffic services, such as generating artificial traffic or combining small services in order to measure [@alertslo].

**Another defensible answer.** Refuse the five days and propose nine, with the sum on the table, if there is no way to replay old requests without outside effects.

**Marking.** Shows why the rate cannot decide at this volume (2). Changes the evidence, instead of only haggling over the date (2). Says what each piece of evidence does not cover (2). Treats the person who checks as a real cost, and asks who they are and what they stop doing (1). Gives each manager a sentence they can accept (1). Says what would change the decision, for example finding out that replaying an old request triggers a charge (2).
:::

## A small study, with real people
**Question.** Does asking for near-miss warnings through a five-line template, in which the cause comes last and is optional, increase the number of warnings and shorten the delay?

**Method.** Invite 10 to 20 teams from one organisation. Draw lots for the order in which each starts to use the template, one group every three weeks; that way everybody receives it, and the comparison exists. Measure warnings per week and, where there is an automatic log, the minutes between the first signal and the warning.

**The data that prevents the mistake.** More warnings may mean more problems or less fear. Compare with a count that does not depend on anybody's willingness, such as failures seen by a machine.

**Threats.** Teams that volunteer already speak up more. A serious incident halfway through the study changes everything. And the record of who warned may turn into policing: store it by team, with consent, and agree beforehand who will **not** have access.

# lembrar
## Discussions that continue
::: debate Should the rollback be automatic?
**In favour:** the machine is not afraid of displeasing a director, and decides at 1.30 pm what a person would put off. The Azure system stops the release on its own and opens a ticket with the evidence for the owning team [@gandalf2020, p. 390]. **Against:** the rollback is a change, and Knight shows what it does when the cause lies elsewhere. **Where the positions meet:** automate the rollback when it has been rehearsed, touches only code and the reading is not mute. In the other cases, the machine stops the wave, and a person chooses. The Azure account reports 92.4% precision in one of the layers [@gandalf2020, p. 389]: even there, some alarms were false, and the people who answer them need to know that.
:::

::: debate Simplicity or rigour in the yardstick?
Google's chapter recommends the simplest model that meets the objective, and warns that chasing technical correctness often leads to overinvestment in modelling [@canario2018]. The Netflix team replies that ordinary tests consulted several times produce too many alarms, and that this wears out the people who release [@lindon2022, p. 2]. They are right under different conditions. A service that releases once a week lives well with two counts side by side. One that releases twenty times a day pays for each false alarm with the team's trust.
:::

::: aberto What a needless pause costs
The literature measures the fault that got through well. On the pause without cause, in this search we found no accepted measure that includes the trust lost in the rule. *How to investigate:* record each pause, the balance at that moment and what the person did, and see whether the chance of somebody overriding it grows with the false pauses of earlier weeks. *Threat:* people who override seldom write it down.
:::

::: aberto Does a blameless review change the next incident?
There are advocates, accounts and a review that asks for better methods [@brown2026]. What is missing is separating the practice from the rest: teams that review this way often also have more people, more time and better managers. *How to investigate:* entry assigned at random by team, as in the plan above. *Data that would make this lesson change its advice:* teams that put the name on the cause giving warning **earlier** than the others.
:::

## One step up
**A principal** does not argue about the Tuesday. She looks for the same `max` in the organisation's other pipelines, that is, every place where missing data disguises itself as a good number. And she asks how many promises with a fixed time depend on a wave nobody was told about.

**A director** reads the distribution. The date gave credit to Otávio; the pause gave work to Iara; the restart gave risk to Nilo; and the wrong rule was nobody's target. Selma has a lever that none of the three has: **her first question on Wednesday**. "Who was it?" teaches the whole organisation to wait 17 minutes. "What would have made this show at 1.30 pm?" teaches something else. And she decides whether a five-person rota is capacity or hope.

## For Monday
1. Switch the collector off in a test environment and look at the dashboard. Does it say "I don't know" or does it say "zero"?
2. Write beside each rate the count that supports it.
3. Rehearse the rollback at a quiet time. Note the minutes and what you had to ask somebody.
4. List the changes that come in without going through the wave. Show the list to whoever decided that.
5. Count the interrupted nights per person in the last two months, with their agreement. If one person has more than half, start there.
6. Agree the sentence that whoever is in command will say on hearing bad news. Rehearsing seems silly until the day it does not.

## What to say when presenting the project
"My pipeline releases in three waves and rolls back in eight minutes. I proved that it does not release without a good reading in every wave, provided that the request count comes from outside the collector. It pauses sound versions in 22% of first windows, and I accepted that price because the doubt is settled in half an hour. What I have not proved is that the most fragile accounts appear in the first wave; that is why I included test accounts." A principal-level panel usually presses on exactly what you did **not** prove. Get there before they do.
