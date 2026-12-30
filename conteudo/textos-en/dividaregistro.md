# ideia
## Three answers, and one property of the whole set
A recorded deviation is a sentence with three blanks filled in: why, whose, until when. What gives the practice its strength, though, is not each record. It is a property of the whole set.

::: definicao Sound register
Let $F$ be the places that break the rule today and $D$ the places with a recorded deviation. The register is **sound** on a given date when three conditions hold:

1. **coverage**: $F \subseteq D$, every violation is explained;
2. **no leftovers**: $D \subseteq F$, every record corresponds to a violation that still exists;
3. **validity**: no record in $D$ is past its deadline.
:::

The lesson's main program checks the first and the third. The second appears in the repair in "Break it on purpose". Without it the register only grows, and a file nobody can read stops explaining anything. When all three hold, the list *is* the answer to "where does this project depart from its own rules?". Few teams can answer that.

```svg alt="Two overlapping circles: on the left, what breaks the rule with no record, which makes the test fail; in the middle, the explained deviation, whose date is checked; on the right, the leftover record, which should be deleted" legenda="Three regions, three actions. The register is sound when both ends are empty and no date in the middle has passed."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><circle cx="158" cy="124" r="93" fill="#43262a" fill-opacity=".75" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="242" cy="124" r="93" fill="#1f3a5f" fill-opacity=".6" stroke="#6aaeff" stroke-width="2.5"/><text x="110" y="20" font-size="15" text-anchor="middle" fill="#fb8b8b">breaks the rule</text><text x="290" y="20" font-size="15" text-anchor="middle" fill="#6aaeff">has a record</text><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="104" y="112">no</text><text x="104" y="132">record</text><text x="200" y="112">explained</text><text x="200" y="132">deviation</text><text x="294" y="122">leftover</text></g><text x="104" y="152" font-size="15" text-anchor="middle" fill="#fb8b8b">fails</text><text x="200" y="152" font-size="15" text-anchor="middle" fill="#facc15">check the date</text><text x="294" y="142" font-size="15" text-anchor="middle" fill="#6aaeff">delete</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">sound register: only the middle part exists</text></svg>
```

## Two species with the same name
The word "deviation" brings together things that call for opposite treatment.

The first species is **temporary**. The rule is right for this case, and today it cannot be met. The supplier changes in March. The deviation has to end, and the date is its main part.

The second is **permanent**. The rule is right in general and wrong for this case. A published example: in an engine control program, the form a rule required made the compiler generate code that was too slow, and there was no other viable compiler. The deviation holds for as long as the product exists.

The MISRA guidelines, used in programs for vehicles and other critical systems, were made with the second species in mind. The record asks for the rule violated, the circumstances in which the violation is acceptable, the reason, the background and the precautions required [@misra2020, p. 12]. The example above comes from the document's appendix, with who raised it, who approved it and the dates of the signatures [@misra2020, p. 26-28]. In the parts we read there is no field for a deadline. That is not carelessness: the justification is technical and does not expire with the calendar.

| | Temporary | Permanent |
|---|---|---|
| the rule is | right for the case | wrong for the case |
| the record answers | when does it end? | under what conditions does it hold? |
| the danger | never ending | serving as an excuse for similar cases |
| the test checks | the date | the scope |

Treating one as the other goes wrong both ways. A permanent deviation with a deadline becomes an empty renewal every ninety days. A temporary one without a deadline becomes permanent in silence. The question that separates them is: *if nothing changes out there, should the rule apply here?*

## What the security standard asks for
The catalogue of controls from NIST, the United States standards agency, deals with the subject in two places. One requires organisations to **identify, document and approve** every deviation from established configuration settings [@nist2020, p. 103]. Another requires a plan of action with milestones to correct the weaknesses found, updated at whatever frequency the organisation defines [@nist2020, p. 88]. These are the two sides of the definition above: the list of exceptions and the way back.

## Neighbours
**Technical debt** is the cost; the deviation is the paper on which you agree to pay it for a while. The sum is in [aula:divida].

**A decision record** changes the rule or creates one. The deviation leaves the rule standing and opens a door with a closing time. When the door does not close, the way forward is a new decision, the subject of [aula:adr] and [aula:adrvivo].

**A comment in the code** explains to somebody who is already reading that line. It alerts nobody.

# imagine
The notice on the scaffolding is right to be there, in sight of whoever walks past. A record kept in a system nobody opens would be a notice in a drawer at the council.

It hides the inspector. The date matters only because somebody comes back. If the inspector stops calling, the expired notice becomes decoration, and people learn that expired notices mean nothing. In the program, the inspector is the test.

And it hides who signs. In the street, the person who wants the scaffolding is not the one who authorises it. In a project it is often the same person, in the same hurry. "Break it on purpose" shows what that has already cost.

# preveja
## "We will come back to it" is a prediction, and it can be checked
Whoever writes "temporary" in a comment is making a prediction. Several studies have measured how often it comes true, and at first sight they quarrel.

::: debate Is debt admitted in comments ever paid?
**Not much.** Aniket Potdar and Emad Shihab, in four projects, found that only 26.3% to 63.5% of it was removed [@potdar2014].

**Nearly all.** Everton Maldonado and colleagues, in five projects and with a classifier instead of a list of expressions, found 40.5% to 90.6%, with a median of 76.7% [@maldonado2017, p. 5-6].

**Removed does not mean paid.** Rungroj Maipradit and colleagues reread a sample of those removals one by one. In 58% of them the problem described had not been solved: the comment went, often together with the surrounding code [@maipradit2019, p. 9]. Fiorella Zampetti and colleagues had already found 20% to 50% of accidental removals, when a whole class or method is deleted [@zampetti2018].
:::

The first two count comments that disappeared. The third and fourth ask why they disappeared. If three quarters go and more than half of the removals repair nothing, the share actually *paid* is close to one third. That last sum is the lesson's. It mixes samples that are similar but not the same, and it serves as an order of magnitude.

The practical consequence lies in the test. Counting records that have disappeared does not measure success. When a deviation leaves the list, the question is whether the **violation** left too, and that is what the coverage condition checks: if the file still breaks the rule and the record has gone, the test fails.

## Writing well helps speed, and helps the outcome less than expected
Haoye Wang and colleagues read 2,863 "to do" comments in well-known Java projects and judged 46.7% to be of low quality: vague, lacking information or useless to the reader [@wang2024todo, p. 1]. The clear ones were resolved in 99 days on average, against 235 for the poor ones. But the *share* resolved hardly changed, 15.7% against 13.2%, a difference without statistical significance [@wang2024todo, p. 20-21].

A good reason, then, helps whoever is going to do the repair. It does not make anyone go and do it. That is an argument in favour of the deadline: the text serves the person who has arrived, and the date is what brings them.

## Silencing a warning is seldom the correction of a tool's mistake
Many people assume that whoever silences a static analysis warning is dealing with a false alarm. Georgios Liargkovas and colleagues classified samples of suppressions in Java projects by hand. False alarms were 4% to 5%. Between 27% and 34% were real problems, left for later [@liargkovas2023, p. 7]. The largest group, above 60%, was of warnings that called for no action in that context, as in test code.

The three situations call for different records. A false alarm calls for a repair to the tool. A wrong context calls for an adjustment to the rule, once. A postponed problem calls for a reason, an owner and a date. A line that says "ignore" does not tell you which of the three it was.

# rodar
## How many deviations a team carries
Suppose $\lambda$ new deviations appear each month. Each lasts until its deadline of $T$ months. On expiry, a share $r$ is renewed for another $T$, and the rest are repaired. How many are open at the same time?

The number of periods a deviation goes through is, on average, $1 + r + r^2 + \dots = 1/(1-r)$, so it lives for $T/(1-r)$ months. Little's law, from [aula:little], says that the number open is the arrival rate times the time spent inside:

$$ L = \frac{\lambda\,T}{1-r} $$

```python rodar
def open_items(months, new, term, renews):
    groups, series = {}, []
    for month in range(months + 1):
        expiring = groups.pop(month, 0) if term else 0
        arriving = new + expiring * renews
        end = month + term if term else "never"
        groups[end] = groups.get(end, 0) + arriving
        series.append(sum(groups.values()))
    return series


print("month  no deadline  term 3, half renew  term 3, 9 in 10 renew")
none = open_items(48, new=2, term=None, renews=0)
half = open_items(48, new=2, term=3, renews=0.5)
most = open_items(48, new=2, term=3, renews=0.9)
for month in [3, 12, 24, 48]:
    print(f"{month:4} {none[month]:10.0f} {half[month]:17.1f} {most[month]:19.1f}")
```

With 2 a month, a term of 3 and half renewed, the list stops at 12. Without a deadline it never stops: two a month, for ever. The last column is the most instructive. With 9 in every 10 renewed, the limit is 60, and in the first two years the curve is hard to tell from the one with no deadline.

```svg alt="Line chart over 48 months: with no deadline the pile reaches 98; with 9 in 10 renewed it reaches 49 and is still rising; with half renewed it settles at 12" legenda="Deviations open at the same time, using the numbers from the program. The solid line has no deadline. The other two have the same three-month term, and only the share renewed changes."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M50 26V206H384" fill="none" stroke="#94a3b8" stroke-width="2.5"/><polyline points="50.0,202.5 56.8,199.0 63.6,195.5 70.4,192.0 77.2,188.5 84.0,185.0 90.8,181.5 97.6,178.0 104.4,174.5 111.2,171.0 118.0,167.5 124.8,164.0 131.6,160.5 138.4,157.0 145.2,153.5 152.0,150.0 158.8,146.5 165.6,143.0 172.4,139.5 179.2,136.0 186.0,132.5 192.8,129.0 199.6,125.5 206.4,122.0 213.2,118.5 220.0,115.0 226.8,111.5 233.6,108.0 240.4,104.5 247.2,101.0 254.0,97.5 260.8,94.0 267.6,90.5 274.4,87.0 281.2,83.5 288.0,80.0 294.8,76.5 301.6,73.0 308.4,69.5 315.2,66.0 322.0,62.5 328.8,59.0 335.6,55.5 342.4,52.0 349.2,48.5 356.0,45.0 362.8,41.5 369.6,38.0 376.4,34.5" fill="none" stroke="#fb8b8b" stroke-width="3"/><polyline points="50.0,202.5 56.8,199.0 63.6,195.5 70.4,192.3 77.2,189.2 84.0,186.1 90.8,183.2 97.6,180.4 104.4,177.5 111.2,175.0 118.0,172.4 124.8,169.9 131.6,167.6 138.4,165.3 145.2,163.0 152.0,160.9 158.8,158.9 165.6,156.8 172.4,154.9 179.2,153.1 186.0,151.2 192.8,149.5 199.6,147.9 206.4,146.2 213.2,144.7 220.0,143.2 226.8,141.7 233.6,140.3 240.4,139.0 247.2,137.6 254.0,136.4 260.8,135.2 267.6,134.0 274.4,132.9 281.2,131.8 288.0,130.7 294.8,129.7 301.6,128.7 308.4,127.7 315.2,126.8 322.0,125.9 328.8,125.0 335.6,124.2 342.4,123.4 349.2,122.6 356.0,121.9 362.8,121.2 369.6,120.5 376.4,119.8" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="3 5"/><polyline points="50.0,202.5 56.8,199.0 63.6,195.5 70.4,193.8 77.2,192.0 84.0,190.2 90.8,189.4 97.6,188.5 104.4,187.6 111.2,187.2 118.0,186.8 124.8,186.3 131.6,186.1 138.4,185.9 145.2,185.7 152.0,185.5 158.8,185.4 165.6,185.3 172.4,185.3 179.2,185.2 186.0,185.2 192.8,185.1 199.6,185.1 206.4,185.1 213.2,185.1 220.0,185.1 226.8,185.0 233.6,185.0 240.4,185.0 247.2,185.0 254.0,185.0 260.8,185.0 267.6,185.0 274.4,185.0 281.2,185.0 288.0,185.0 294.8,185.0 301.6,185.0 308.4,185.0 315.2,185.0 322.0,185.0 328.8,185.0 335.6,185.0 342.4,185.0 349.2,185.0 356.0,185.0 362.8,185.0 369.6,185.0 376.4,185.0" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="9 5"/><g font-size="15" fill="#e6edf3" text-anchor="end"><text x="42" y="190">12</text><text x="42" y="40">98</text><text x="42" y="125">49</text></g><text x="376" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">48</text><text x="216" y="246" font-size="15" text-anchor="middle" fill="#94a3b8">months</text><text x="274" y="66" font-size="15" text-anchor="end" fill="#fb8b8b">no deadline</text><text x="376" y="154" font-size="15" text-anchor="end" fill="#facc15">9 in 10 renewed</text><text x="376" y="201" font-size="15" text-anchor="end" fill="#34d399">half renewed: stops at 12</text></svg>
```

The formula puts the efforts in order. Halving the term halves the list, *if* the share renewed does not change. With less time to do the repair, it tends to rise. Bringing renewals down from 90% to 80% also halves the list, and halves with it the number of expiries per month, which is $\lambda/(1-r)$. **What controls the pile is what happens on expiry**, not the length of the term.

## Where a ninety-day limit comes from
The challenge's 90-day limit looks like custom. A similar number can be derived.

A short term costs reviews. A long term costs deviations that stay open after the reason has gone, without anyone noticing. Let $R$ be the cost of a review, $h$ the monthly friction of a deviation without a reason, and $m$ the average time until the reason vanishes. Starting with a living reason, the average needless time in a term $T$ is $T - m(1 - e^{-T/m})$. When $T$ is small beside $m$, that is about $T^2/(2m)$, and the cost per month becomes

$$ \frac{R}{T} + \frac{h\,T}{2m} \quad\Rightarrow\quad T^* \approx \sqrt{\frac{2\,R\,m}{h}} $$

It has the same form as the cleaning interval in [aula:divida]: one cost that thins out against another that grows. With invented figures, half a day per review and one day a month of friction:

```python rodar
from math import exp, sqrt


def cost_per_month(term, review, friction, vanishes_in):
    needless = term - vanishes_in * (1 - exp(-term / vanishes_in))
    return (review + friction * needless) / term


def best_term(vanishes_in):
    terms = [t / 10 for t in range(5, 241)]
    return min(terms, key=lambda t: cost_per_month(t, review, friction, vanishes_in))


review, friction = 0.5, 1
print("reason vanishes in  best term  formula")
for vanishes_in in [3, 12, 48]:
    best = best_term(vanishes_in)
    formula = sqrt(2 * review * vanishes_in / friction)
    print(f"{vanishes_in:11} months {best:7.1f} months {formula:6.1f}")
```

For reasons that last a year, the term comes out at three to four months. The number matters less than the square root. A reason that lasts four times longer calls for a term only twice as long. A single 90-day term for everything is an acceptable compromise, and it is too short for a reason that lasts years. If yours does, go back to the question in "The idea": it may be a permanent deviation.

## How many to start with: the ratchet
A new rule arrives in an old project and finds 40 violations. Writing 40 reasons in an afternoon produces 40 bad reasons. A well-known way out is to freeze the number and let it only go down.

```python rodar
def check(count, limit):
    if count > limit:
        return f"{count}: fails, the limit was {limit}", limit
    if count < limit:
        return f"{count}: passes, the limit drops to {count}", count
    return f"{count}: passes", limit


limit = 40
for count in [40, 38, 39, 38, 31, 33]:
    message, limit = check(count, limit)
    print(message)
```

The ratchet guarantees one thing by construction: the sequence of limits never rises. If everyone who touches an old file repairs it, the number falls without a special project.

It has a blind spot, close to the third line. Somebody who repaired two and created one new violation would have passed, because only the total is looked at. The new one came in without an explanation. So the ratchet serves the *old* stock, and the record with a reason, an owner and a date serves whatever is born from today on. The two lists are kept apart.

## The day the test fails by itself
A test that depends on the date has a cost the lesson has already named: it may fail on a day with no change. There are two worse effects. An urgent fix gets stuck behind a deadline that has nothing to do with it. And whoever goes back to an old version of the code can no longer get it to pass, because for that version every deadline has already gone by.

One division settles both. On the path of each change, check **coverage and leftovers**, which depend only on the code. In a daily task, check **validity**, which depends on the clock, and have it open an item for the owner. The deadline keeps its teeth if that item blocks the next *planned* release, and not the repair of a failure at three in the morning. The lesson's function already allows this, because it receives the date from outside.

# linhas
## The scope of the record is part of the promise
Line 4 records `imports.py`, one file. Recording the folder would be shorter. What is lost?

```python rodar
from fnmatch import fnmatch


def unrecorded(outside, records):
    return [f for f in outside if not any(fnmatch(f, r) for r in records)]


january = ["legacy/imports.py", "legacy/exports.py"]
june = ["legacy/imports.py", "legacy/billing.py", "legacy/notices.py"]
wide = ["legacy/*"]
narrow = ["legacy/imports.py", "legacy/exports.py"]

for name, records in [("wide", wide), ("narrow", narrow)]:
    print(name, "January:", unrecorded(january, records))
    print(name, "June:   ", unrecorded(june, records))
print("left over in June:", [r for r in narrow if r not in june])
```

With the wide record, January and June look the same. Between them two new violations were born, and the test said nothing: the reason written for two files came to cover two others that nobody had assessed. The narrow record reports the new ones and also shows what was left over.

::: teorema One record per place hides no new violation
Suppose each record names a single place, and the test fails when $F \not\subseteq D$. If at some instant the test passes and later a violation appears in a place that was in neither $F$ nor $D$, the test fails until somebody records it or repairs it.
:::

::: demonstracao
Let $x$ be the new place. After the change, $x \in F$. Since each record names one place only, and none names $x$, we have $x \notin D$. So $F \not\subseteq D$, and the test fails. The situation changes only if $x$ leaves $F$, which is the repair, or enters $D$, which is the record.
:::

The assumption of a single place is the first to be abandoned, out of weariness. In the samples studied by Liargkovas and colleagues, the commonest scope of the exclusions made in configuration files was a whole class [@liargkovas2023, p. 6]. MISRA accepts one record for many places, with one demand: a list or a unique tag that makes it possible to find *every* occurrence [@misra2020, p. 12]. The reason may be a single one. The scope has to be enumerable.

The theorem also has a limit worth stating. A "place" in the program is a file. A second violation inside `imports.py` passes without notice. The smaller the place, the more the record protects, and the more it breaks when the code moves to another line.

## Waiting for a date, or for a fact?
The lesson's supplier changes in March. What if it changes in February? A deviation that is waiting for something has two possible endings, and the date is the less informative one.

Maipradit and colleagues looked for comments of this kind, "remove when such a thing exists". They were 5% of the sample. They showed that the condition can be recognised automatically in a good share of cases, which would make it possible to say when the repair can already be done [@maipradit2019, p. 3 and 9]. If the record itself keeps the condition in a form a program understands, there is no need to guess.

```python rodar
from datetime import date


def version(text):
    return tuple(int(part) for part in text.split("."))


def status(deviation, today, installed):
    part, minimum = deviation["waits_for"]
    if version(installed[part]) >= version(minimum):
        return "ready to repair"
    return "expired" if today > deviation["until"] else "waiting"


deviation = {"waits_for": ("xml-reader", "2.10"), "until": date(2027, 3, 31)}
moments = [
    (date(2027, 1, 15), "2.9"),
    (date(2027, 2, 10), "2.10"),
    (date(2027, 4, 1), "2.9"),
]
for today, installed in moments:
    print(today, installed, "->", status(deviation, today, {"xml-reader": installed}))
```

Version 2.10 arrived in February, and the record said so with seven weeks to spare. If it does not arrive, the date still calls. The rule is **the condition or the deadline, whichever comes first**. The condition alone will not do: what you are waiting for may never happen, and then nobody is called.

Notice the function `version`. Comparing the texts `"2.10"` and `"2.9"` would give the wrong order, because text is compared letter by letter. It is a classic mistake, and here it would hide for ever that the wait was over.

## Whoever asks is not whoever approves
The `owner` field says who answers for the deviation. It remains to say who accepted it. MISRA requires the consent of a designated technical authority and lists what does not count as a reason. First on the list is the convenience of the developer [@misra2020, p. 13]. In the appendix's example, the person who raises it and the one who approves it are different, with a month between the signatures [@misra2020, p. 26].

The same document sorts rules into three classes. *Mandatory* ones accept no deviation at all. *Required* ones accept it, with a record. *Advisory* ones may be violated without a record, provided the violation is identified [@misra2020, p. 15]. That classification saves a great deal of argument. A project that decides calmly which rules never have exceptions does not have to decide it on the eve of a release.

## "Sign it for me": the deviation requested by the person in charge
The rule of two signatures works well among colleagues. It is properly tested when the request comes from the boss of whoever would write the record. The scene is composite and fictional, and the numbers are made up.

A newspaper has a rule: no vote count reaches the front page without passing through the checking service, which compares it with the official source and takes 40 seconds. On the Thursday before the election, Heitor, the executive editor, stops at the desk of Samira, who leads the team. "On Sunday I want a direct route. Last time, the competition had it two minutes before us." Samira replies that this is a deviation and needs a record. He is already leaving: "write anything and sign it for me".

### What is at stake for each of them
Heitor answers for the night's audience, and Sunday's advertising has been sold. He saw the team lose a race because of 40 seconds nobody had explained to him.

Samira is thinking about the error. A wrong number on the front page, on election night, becomes an image that circulates for years. And she knows whose finger will be on the button: Lauro, the duty editor, who hasn't been consulted.

Lauro is the only one who will work **inside** the deviation. If it goes well, the newspaper was quick. If it goes badly, it was him.

### Whoever breaks a rule for the company's good often pays alone
Elizabeth Morrison studied rules broken in order to help: to work more efficiently, to assist a colleague, to serve a customer well. In an experiment with scenarios, this was more likely with autonomy, with colleagues who did the same, and in people more willing to take risks [@morrison2006]. Jason Dahling and colleagues measured how such people are rated. Those who most often broke rules with good intentions received **worse** performance ratings, from supervisors and from peers alike [@dahling2010]. We read both abstracts. It is an association, and the path may run another way: perhaps people who perform worse break more rules.

Even with that doubt, the direction matters to Lauro. Meaning to help didn't guarantee a good rating. A record with the name of whoever decided protects whoever carries it out. It protects Heitor too, because it says what he authorised, and that it was no more than that.

| Samira's answer | Gains | Loses |
|---|---|---|
| "You can't, it's the rule" | the rule intact until Sunday | the conversation: Heitor asks someone else, who does it |
| Do it and say nothing | Thursday's peace | Lauro, if something fails, and the rule on Monday |
| Record a narrow deviation, with his name | a limit that can be checked | her Friday, and some of the boss's goodwill |

She writes five lines and takes them to him. **Where:** only the results panel, and not the rest of the page. **When:** Sunday, from 5 pm to midnight, and the route closes by itself. **Why:** the competition published two minutes earlier. **Safeguard:** a second person reads each number with Lauro, and the panel carries the label "being checked". **Who accepts the risk:** Heitor.

He reads it and complains about the label, which "looks insecure". Samira offers a trade: without the label, the 40 seconds stay. Heitor thinks, keeps the label and signs. The word "anything" leaves the conversation once there is a line with his name on it.

On Sunday, 46 updates go out, and one of them is wrong for three minutes. On Monday, Heitor wants to keep the route open: "it worked". The next part shows the same reading on a scale beyond comparison. Samira doesn't renew. She shows where the 40 seconds went: 28 were a fixed wait, written years before for a slow source that no longer exists. Without it, checking takes 12. The rule stays, and the reason for breaking it almost disappears.

The cost doesn't disappear. It was seven hours for two people, a lost Friday and a wrong number live. And Samira swallows an awkward truth: her team knew about the delay and never measured it, until someone important wanted to go around it.

::: exercicio Answer "sign it for me"
Your boss asks for an exception in the corridor and tells you to sign it in his place. Write the message you send next, in up to five sentences.
:::
::: solucao
One version: "Heitor, we can open the route on Sunday, from 5 pm to midnight, for the results panel only. The risk is a wrong number going out unchecked, and Lauro will be the one at the button. I have written the record in five lines, and the acceptance has to be yours, because I can't take that on in your place. If you would rather not sign, we keep the 40 seconds, and I look for where to cut them. Can you reply by 3 pm, so there is time to test?"

**Marking, from 0 to 5.** Says what is possible, with a place and a time to end (1). Names the risk and who will be exposed (1). Hands the signature back without accusing (2). Offers a way out if the answer is no (1). Lose a point for using the record as a threat. If the request is illegal or hides an error, the way is the company's formal channel, and not a well-written deviation.
:::

**One step up.** A principal reads every shortcut requested from above as a missing measurement: the rule is expensive for someone, and nobody had said how much. A director remembers praising, the year before, the person who "sorted it out without red tape" on the night a document leaked. The praise was public. The team understood which rule was really in force.

# quebre
## Three thousand exceptions, all signed
The list of names without dates looks like the carelessness of a small team. One of the best-known engineering organisations in the world reached the same place by another road.

In 2003 the space shuttle Columbia broke up on its return to Earth, and the seven people on board died. The board that investigated the accident looked, among many other things, at the system of exceptions. There were 3,233 waivers for components whose failure would mean the loss of the vehicle and crew. More than 36% of them **had not been reviewed in ten years** [@caib2003, p. 189].

Each had been through a process. It had a reason and a signature. What was missing was somebody coming back.

## How the deviation becomes normal
The report uses a concept from the sociologist Diane Vaughan, the **normalisation of deviance**. The design did not foresee foam coming loose from the tank. When it did and nothing serious followed, the analysis concluded that it could be tolerated. That first decision became a precedent. Later episodes stopped being a sign of danger and became proof that everything was within expectations, and the limit of the acceptable went on widening [@caib2003, p. 196]. The same pattern had appeared before the loss of Challenger, in 1986, with another part.

The mechanism needs no bad faith. John Banja described in hospitals the sentences that sustain it: the rule is silly and slows us down; I did not know about it; I am breaking the rule for the patient's good; it does not apply to me; nobody dares to speak up [@banja2010]. He tells of nurses who shared passwords with one another so as not to interrupt the colleague who was meant to witness a disposal. Each exchange was reasonable. Together, they did away with the control.

::: limite What can be carried over to a software project
A space shuttle is not a file with a `print` in it. The comparison does not say that small exceptions lead to disasters. It shows a mechanism: **the absence of consequences is read as proof of safety**. A register interrupts that reading at one point only, the expiry, by making somebody answer again why this is acceptable. That it reduces accidents in software is the lesson's inference, not a measured result.
:::

## The test passes, and the process is broken
The defects below live happily with a green dashboard.

**Automatic renewal.** The deadline passes, somebody changes 2027 to 2028 and moves on. The reason is the same text. A rule that helps: renewal requires a *new* reason, or a sentence saying why the old one still holds. Count the renewals in the record itself.

**The approver is in a hurry.** In the shuttle programme, the same management answered for schedule, cost, safety and waivers to the requirements. The board saw a failure of balance in this and recommended an independent technical authority, the only one with power to grant waivers [@caib2003, p. 192-193]. A team of six cannot set up a body like that. It can ask that the second signature come from somebody who gains nothing from the release.

**The owner has left.** "Talk to Noemi" does not help if she has changed companies. Record a role or a team beside the name, and make the test refuse owners who are no longer on the list of people.

**The register lives far away.** Laerte Xavier, in a thesis at UFMG in Brazil, looked for links between debt comments in the code and open issues about debt, in projects that used both. Only 0.36% of the comments cited an issue [@xavier2022, p. 66]. The two systems run apart. If the register is kept outside the project, the line of code has to carry its number.

**There was no process.** Giulia Oliveira, in a dissertation at UNESP in Brazil, surveyed 18 people from a Brazilian start-up. For 61%, the temporary solution was discussed with the team. Even so, 39% rarely recorded the debt, and the reason most often cited for not recording it was the lack of a clear process [@oliveira2026, p. 70-71]. The conversation existed. The paper did not. The group is small and from a single company, and the portrait is recognisable.

## When recording gets in the way
A record costs the attention of whoever writes, approves and renews it. Three signs suggest that the problem is the rule and not the team.

The first is *concentration*. If half of the deviations are from the same rule, they are voting against it. Liargkovas and colleagues saw something similar in silenced warnings: a few kinds account for most of the suppressions, and they suggest improving those first [@liargkovas2023, p. 8].

The second is the *repeated reason*. When the same case turns up for the fifth time, write it down once. MISRA calls this a deviation permit: a use case approved in advance, with requirements, which later records cite [@misra2020, p. 12-13]. The effort of judging is made once, calmly.

The third is *silence*. A project with demanding rules and no deviations may be exemplary. It may also be a place where people have learnt not to say. Ask before you celebrate.

# agora
## Exercises
::: exercicio Review this record
"File: `reports/*`. Reason: legacy. Owner: team. Until: 31/12/2099." Point out the four defects and rewrite it, inventing the missing facts.
:::
::: solucao
The scope is a folder, and it will cover files that do not exist yet. "Legacy" describes the age, not what prevents the rule from being met. "Team" does not say which one or who. The date is a polite way of saying never.

A better version: "File: `reports/closing.py`. Reason: the accountant reads the output on screen until the new dashboard goes live. Owner: Ravi, Finance team. Approved by: Lúcia, platform. Waits for: dashboard version 1.0. Until: 30/04/2027."
:::

::: exercicio How long the list will be
A team creates 3 deviations a month, with a term of 2 months, and renews 40%. How many stay open? It wants 6 at most. Compare two changes: shortening the term and renewing less.
:::
::: solucao
$L = 3 \times 2 / (1 - 0.4) = 10$.

Shortening the term with the same renewals: $3T/0.6 \le 6$ gives $T \le 1.2$ months. Expiries per month are $\lambda/(1-r) = 5$, whatever the term, because each deviation goes through $1/(1-r)$ expiries.

Renewing less with the same term: $6/(1-r) \le 6$ gives $r = 0$, that is, no renewals at all. That is asking too much. The realistic route combines the two, or goes for $\lambda$: with 2 new ones a month, a term of 2 and 30% renewed, the list sits at 5.7.
:::

::: exercicio A test that leaves the night alone
Divide the three conditions of the sound register into two tests: one that runs on every change and one that runs once a day. Justify it by the input each condition depends on. What happens when each test is run on a version from two years ago?
:::
::: solucao
Coverage and leftovers depend only on the code and the register, which are in the same version. They go in the first test. Run on an old version, it gives the same result as it did then.

Validity depends on the clock as well. It goes in the second, which looks only at the current version. Run on an old version with today's date, it would report everything as expired, to no purpose at all. Run with that version's own date, it answers a good question: were the deadlines in order when it was released?
:::

::: exercicio Temporary or permanent
Classify each and say what the record should contain: (a) a module uses a weak hashing algorithm to name temporary files, and the rule bans that algorithm; (b) a service accepts an old version of encryption because a partner will replace its equipment only in August; (c) tests use fixed data in the code, and the rule says to read it from configuration.
:::
::: solucao
(a) Permanent: the rule protects secrets, and there is no secret there. The record states the condition, "for names only, never for passwords or signatures", and the scope, the exact function. (b) Temporary: a reason, an owner, a control that reduces the risk in the meantime, a date in August. (c) Neither. The rule was not written for tests. Change its scope once, instead of recording a hundred deviations.
:::

::: exercicio How many renewals are enough? (qualifying level)
You believe that 10% of the project's rules are wrong for the case in which they are contested. If the rule is wrong, the deviation is renewed with probability 0.9 at each expiry; if it is right, with probability 0.3. After $k$ renewals in a row, what is the probability that the rule is wrong? From what $k$ does it pass one half? Generalise, and discuss the weakest assumption.
:::
::: solucao
By Bayes' rule, the odds in favour of "wrong" start at $0.1/0.9 = 1/9$ and, at each renewal, are multiplied by $0.9/0.3 = 3$. After $k$ renewals they are $3^k/9 = 3^{k-2}$. The probability is
$$ \Pr[\text{wrong} \mid k] = \frac{3^{k-2}}{1 + 3^{k-2}} $$

For $k = 0, 1, 2, 3$: 10%, 25%, 50%, 75%. With two renewals, the doubt is evenly balanced. At the third, the likeliest thing is that the problem is the rule.

In general, if the initial odds are $c$ to 1 and the ratio between the two probabilities of renewal is $\rho$, you pass one half when $c\,\rho^k > 1$, that is, $k > -\ln c / \ln \rho$. Here $c = 1/9$ and $\rho = 3$, and the sum gives $k > 2$.

The weak assumption is independence. If every renewal was made by the same hurried person, the third brings no new information, and the sum exaggerates. The remedy is to change who assesses, not to increase $k$. A practical rule remains: **at the third renewal, take the rule to the meeting, not the deviation**. $\blacksquare$
:::

## A research plan that fits into one term
**Question.** Does putting a date in a pending-work comment raise the chance of its being *resolved*, and not only removed?

**Data.** In open projects with a long history, separate pending-work comments with an explicit date or condition from similar comments without one, from the same project and period.

**Method.** Follow each until it goes or until the history ends, treating those still there as incomplete observations and not as failures. For the ones that went, read the change and classify it as resolved or deleted, with two people and a measure of agreement. The distinction is the one Maipradit and colleagues showed to be necessary.

**Threats.** People who write dates are already more careful. Comparing comments by the same person reduces that. Comments with dates are rare, and the sample may fall short.

# lembrar
## Allow with a record, or forbid outright?
::: debate Two ways of protecting a rule
**Few waivers.** The Columbia board compared the agency with the United States Navy's submarine safety programme. There, requirements are clear, achievable and admit hardly any waivers. At the agency they were clear too, and more readily waived [@caib2003, p. 183]. The lesson is that a rule with many doors stops being a wall.

**Well-made waivers.** MISRA starts from the view that violations are sometimes unavoidable, and that claiming compliance is meaningful only when they go through a clear process [@misra2020, p. 12]. Whoever forbids everything gets hidden violations.

The two fit together. *Achievable* is the word that joins them. A rule that can be met may be strict. One that cannot will be broken, with or without paper. Sorting rules into mandatory, required and advisory puts each under one of the regimes before the pressure comes.
:::

## What is still open
::: aberto Does the record change the outcome?
**Question.** Do teams that record exceptions with a deadline repair more than those that only comment? There are signs in favour. In Xavier's thesis, two teams at a public company that began to document and plan their debt closed a relevant part of it [@xavier2022, p. 96-98]. That is two teams, with no comparison. We did not find in this search an experiment that isolates the effect of the *deadline*.

**How to investigate.** Within one organisation, choose at random which records receive a date and which receive only a reason and an owner. **Threat.** Teams talk to each other. **It would change the conclusion** to find that the reason and the owner alone give the same result.
:::

::: aberto Deviations admitted by people who did not write the code
**Question.** What changes when the stretch outside the rule came from a coding assistant? Abdullah Al Mujahid and Mia Imran found 81 comments, among 6,540 that mentioned such tools, in which the person admitted something pending in the generated code: postponed testing, incomplete adaptation, limited understanding [@mujahid2026]. The number is small and reaches only those who confess.

**How to investigate.** Ask for a reason and an owner for these stretches too, and compare the time to repair. **Threat.** The origin of the code is not always declared. The `owner` blank gains weight: somebody has to answer for something nobody there wrote.
:::

::: aberto When many small deviations add up to a large risk
**Question.** How should the set be assessed? Each deviation is approved on its own. The Columbia board pointed out that the episodes were examined one at a time, which made them look weak [@caib2003, p. 196]. Two harmless deviations may combine.

**How to investigate.** Review the whole list from time to time by component, not by date, and note the pairs that add up. **Threat.** Judgement about combinations belongs to specialists and is hard to repeat. This is an old problem in safety engineering, and not only in software.
:::

## What to take away
An accepted deviation is a debt with a receipt. The receipt serves three people: whoever reviews today, whoever will do the repair, and whoever will one day ask why the project is like this.

The test guarantees what is mechanical: that nothing goes unrecorded, that nothing is left over, that the date calls somebody. What is human stays with you: a reason that convinces, a second signature without hurry, and the courage to change the rule when the same door is opened for the third time.
