# ideia
## Three contracts go through the same door
The first pass gave three habits: follow the address, save by key and count calls. Each of them is half of a **contract**, a promise between whoever calls and whoever answers. The other half is worth seeing, because that is where integrations break.

::: definicao The three contracts
- **Reading.** The server promises that each record of the query is on some page and that a missing address means the end. The reader promises to follow every address without interpreting it.
- **Writing.** The server promises that the same key leads to the same record. The writer promises that repeated content can be applied again without changing the result.
- **Budget.** The server accepts up to $Q$ calls in any 24-hour window. The caller promises to fit, added to everyone else who uses the same organisation.
:::

The three are different in nature. The first is about **completeness**: nobody missing. The second is about **repetition**: nobody twice. The third is about **living together**: nobody pushed out. A program can keep two and break the third for months. The third is the most common case, because no test by a single team can see it.

## The address is a sealed ticket on purpose
The response carries `nextRecordsUrl`, and the first pass asked you to treat it as a sealed ticket. The rule looks like a whim until you read the reason written by people who design APIs at large scale. Google's public guide for its own APIs says that the page marker must be **opaque**, impossible to interpret for whoever receives it. The reason is direct: if it can be taken apart, someone will take it apart, and from then on the internal format becomes part of the contract and can no longer change [@aip158].

The same guide has the general version of the short-page defect. The server may return fewer records than you asked for, **zero** included, before the end. The empty marker is the only sign that it is over [@aip158]. Salesforce's documentation says something compatible: up to 2,000 records at a time, and the page may come smaller depending on the size and complexity of the records [@apirest68, p. 303]. Two competing companies arrived at the same rule. Whoever programs against any paginated API can adopt it as a default: **count on the marker, never on the size**.

There is one difference worth noting. Salesforce's response also carries `done` and `totalSize`. They serve for checking, and not for deciding when to stop.

## Idempotent does not mean "repeat it whenever you like"
Saving by external key is usually described with a single word, **idempotent**. The HTTP standard is precise: a method is idempotent when the intended effect of several **identical** requests is the same as that of one [@rfc9110, section 9.2.2]. The PATCH method, used for this kind of save, does not carry that guarantee by nature, but can be used in a way that has it [@rfc5789, section 2].

In symbols, if $f$ is the save, idempotence is $f(f(x)) = f(x)$. Read what the formula does **not** say. It does not say that $f$ and another save $g$ may change places. If someone corrects the record between the first send and the repeat, the repeat wipes out the correction. The section on the repeat that arrives late shows this happening, with the remedy.

[aula:idem] builds the idempotency key from nothing. Here the subject is the risk left over once the key exists.

## The quota is a window that moves, and that changes the planning
"A hundred thousand a day" suggests a jar that fills up at midnight. It is not like that. The limit holds for the total of calls in any 24 running hours, across the whole organisation [@limites2026, p. 2-4]. The document's own example helps: a test organisation with 15,000 calls, which spent 14,500 at 5 a.m. on Wednesday and 499 at 11 p.m., can make only one more until 5 a.m. on Thursday [@limites2026, p. 5].

::: definicao Quota over a running window
Let $c(s, t]$ be the number of calls between instants $s$ and $t$. The quota is respected if, for **every** instant $t$, $c(t - 24\text{h},\, t] \le Q$. A limit per calendar day demands this only at the instants of midnight, and is therefore weaker: it allows up to $2Q$ in a short interval around the turn of the day.
:::

Other designs exist. In the **token bucket**, tokens drip at a steady rate and build up to a maximum. In the **leaky bucket**, requests leave at a fixed rate and the excess is dropped. The running window counts what happened in the last period [@farkiani2025, section I]. [aula:limite] shows how to build each one on the answering side. On the calling side, the practical question is one: *when can I call again?* With tokens, in moments. With the 24-hour window, only when yesterday's calls leave the count.

## Volume does not choose the API on its own
The first pass compared 40,000, 200 and 16 calls. One option in between is missing, and it changes the sum. The REST API accepts a **composite** request, with up to 25 requests inside, of which up to 5 may be group saves, and the documentation says that the whole set counts as **one** call [@apirest68, p. 356-357]. Five groups of 200 make 1,000 records per call.

```python rodar
from math import ceil


def by_api(records):
    return {
        "one per call": records,
        "group of 200": ceil(records / 200),
        "5 groups in 1 request": ceil(records / 1_000),
        "file": 3 + 10 + 3,
    }


volumes = (50, 2_000, 40_000, 1_000_000)
table = {v: by_api(v) for v in volumes}
print(f"{'':22}" + "".join(f"{v:>10}" for v in volumes))
for name in table[50]:
    row = "".join(f"{table[v][name]:>10}" for v in volumes)
    print(f"{name:22}{row}")
```

The last line assumes a single file, of up to 100 MB, which is the recommended size for sending [@limites2026, p. 8], and ten questions about progress.

The box office's 40,000 updates fit into 40 calls through the ordinary door. That weakens an argument often heard, that Bulk API is needed "because of the quota". At 40 against 16, the quota has stopped deciding. Other questions decide:

| Question | Pulls towards REST in groups | Pulls towards a file |
|---|---|---|
| Is anyone waiting for the answer? | yes | no |
| Who controls batch, failure and new attempt? | your program | the platform, for the most part |
| How long can you wait? | seconds | no promised deadline |
| What if the network drops halfway? | you know how far you got | the file is already there |

Not every package comes cheap. In the similar resource called *batch*, each request inside **counts** towards the limit [@apirest68, p. 378]. Two resources with close names, on the same page of the index, with opposite charging rules. The point at which the guide suggests Bulk API, above 2,000 records [@limites2026, p. 6], is a recommendation by the provider, and not a measurement published with a method.

# imagine
## The serial story misleads in two places
The serial story is right about the sign of the end: the words "continued in number 2" are worth more than the thickness. The subscriber number is right too, because it is the subscriber, and not the delivery person, who says whose record it is.

**The serial is already printed.** The instalments do not change while you read. When you read a living system, someone may register, change or delete a person between the first and the third page. The documentation guarantees the path to the end of the list. We looked in the guide for a promise that the list is a photograph of the starting moment and did not find one in this reading. So a careful program compares totals, drops repeated identifiers and treats the reading as **almost** simultaneous.

**The news-stand has no queue.** In the story, buying one more instalment gets in nobody's way. In the organisation, each call of yours is one fewer for the site, the shop and the box office. A better picture of the quota is the water tank of a block of flats: everyone turns on their own tap, nobody sees the level, and the top floor is the one that finds out it has run dry.

# preveja
## The same load, at another time, breaks a quota that "had room"
Before reading the program, make your prediction. The museum's systems spend 90,000 calls a day, spread evenly. A load of 25,000 runs every night at 10 p.m. That makes 115,000 a day, with a quota of 120,000. On the third day, to let the team go home earlier, someone brings the load forward to 8 a.m. That day's total is still 115,000. Does it fit?

```python rodar
QUOTA = 120_000


def spend_per_hour(load_hours):
    hours = []
    for start in load_hours:
        day = [3_750] * 24
        day[start] += 25_000
        hours += day
    return hours


def worst_window(hours):
    totals = []
    for end in range(24, len(hours) + 1):
        totals.append((sum(hours[end - 24 : end]), end))
    return max(totals)


for name, loads in {
    "always at 22:00": [22, 22, 22],
    "on the third day, at 08:00": [22, 22, 8],
}.items():
    hours = spend_per_hour(loads)
    days = [sum(hours[d * 24 : d * 24 + 24]) for d in range(3)]
    worst, end = worst_window(hours)
    print(name)
    print("   by calendar day:", days)
    print("   worst 24-hour window:", worst, "| fits:", worst <= QUOTA)
```

It does not. Between 8 a.m. on the second day and 8 a.m. on the third, **two** loads went in: the 10 p.m. one and the 8 a.m. one. The worst window has 140,000. The three calendar totals are identical, and any report by day would say that nothing happened. The first victim is not even the load: it is whoever calls right after it, perhaps the site.

```svg alt="Three days with 115,000 calls each; the 24-hour window between the second and the third day holds two loads and adds up to 140,000" legenda="Each grey box is a calendar day. The dashed frame is a 24-hour window: count the yellow bars inside it."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Three equal days, one full window</text><rect x="20" y="64" width="118" height="60" rx="3" fill="#17202c" stroke="#a9b7c6"/><text x="79" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">day 1</text><text x="79" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">115,000</text><rect x="140" y="64" width="118" height="60" rx="3" fill="#17202c" stroke="#a9b7c6"/><text x="199" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">day 2</text><text x="199" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">115,000</text><rect x="260" y="64" width="118" height="60" rx="3" fill="#17202c" stroke="#a9b7c6"/><text x="319" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">day 3</text><text x="319" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">115,000</text><rect x="185" y="58" width="122" height="72" rx="3" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><rect x="130" y="68" width="8" height="52" rx="3" fill="#facc15" stroke="none"/><text x="126" y="100" fill="#facc15" font-size="15" text-anchor="end">10pm</text><rect x="250" y="68" width="8" height="52" rx="3" fill="#facc15" stroke="none"/><text x="246" y="100" fill="#facc15" font-size="15" text-anchor="end">10pm</text><rect x="300" y="68" width="8" height="52" rx="3" fill="#facc15" stroke="none"/><text x="296" y="100" fill="#facc15" font-size="15" text-anchor="end">8am</text><text x="246" y="176" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">24 hours: 140,000</text><text x="16" y="204" fill="#e6edf3" font-size="15" text-anchor="start">In yellow, the loads of 25,000.</text><text x="16" y="224" fill="#a9b7c6" font-size="15" text-anchor="start">The window catches two; the calendar, one.</text></svg>
```

Intuition fails because it thinks of days as separate boxes. Three rules come out of the example. Bringing a load forward counts double until yesterday's leaves the window. So does redoing a load that failed. And the slack that matters is that of the **worst window**, which shows up only with a measurement by the hour.

## The error code says less than it seems to
Another prediction that often fails: on going over the quota, what response arrives? People who have worked with other APIs answer 429, the code created for "too many requests", which may come with a notice of how long to wait [@rfc6585, section 4]. Salesforce answers **403**, with the text `REQUEST_LIMIT_EXCEEDED` in the body [@apirest68, p. 16].

The change of one number has consequences in the program. In HTTP, 403 means that the server understood and refuses, and the standard recommends that the client should **not** repeat automatically with the same credentials [@rfc9110, section 15.5.4]. A generic library can do one of two wrong things: treat it as a missing permission and wake up the person who looks after access, or fail to recognise the limit and never open the circuit breaker. The remedy is to read the body and give this error a name of its own inside your program.

# rodar
## How often to ask "is it done yet?"
Bulk API works in the background, and your program needs to know when to fetch the result. Asking every minute finds the end at once and spends one call a minute. Asking every hour saves calls and comes late. You can do better without knowing how long the load will take: **double the wait** after each question.

::: teorema The price of doubling
Start by waiting $w$ and double after each question. If the load lasts $T$, then the number of questions is $\lceil \log_2(T/w + 1) \rceil$, and the delay between the end and the discovery is less than $T + w$.
:::
::: demonstracao
Question number $k$ happens at instant $S_k = w + 2w + \cdots + 2^{k-1}w = w(2^k - 1)$. The discovery happens at the first $k$ with $S_k \ge T$, that is, $2^k \ge T/w + 1$, which gives $k = \lceil \log_2(T/w+1) \rceil$.

As for the delay, the previous question happened before the end: $S_{k-1} < T$. Since $S_k = 2S_{k-1} + w$, we have $S_k < 2T + w$, and the delay $S_k - T$ is less than $T + w$.
:::

The worst case is unpleasant: a load of 90 minutes may be discovered more than half an hour late. A **ceiling** on the wait corrects this. With a ceiling $m$, the delay never goes above $m$, and the number of questions goes back to growing with $T$, much more slowly.

```python rodar
def watch(duration, wait, following):
    now, checks = 0, 0
    while now < duration:
        now += wait
        checks += 1
        wait = following(wait)
    return checks, now - duration


rhythms = {
    "every minute": lambda w: w,
    "doubling": lambda w: 2 * w,
    "doubling up to 15": lambda w: min(2 * w, 15),
}
for duration in (3, 20, 90, 240):
    print(f"the load takes {duration} minutes")
    for name, following in rhythms.items():
        checks, late = watch(duration, 1, following)
        print(f"   {name:18} {checks:>3} checks, late by {late}")
```

For 240 minutes, that is 240 questions at the fixed rhythm, 8 when doubling and 19 with a ceiling of 15 minutes. The museum's deadline is 7 a.m., and the load starts at 10 p.m.: a delay of up to 15 minutes changes nothing, and the 19 fit into any quota. Choosing the ceiling is a business sum. What is it worth to know one minute earlier?

This is a limit on how long **your** program waits, and not a forecast of how long the platform takes. The guide promises no deadline, and the duration depends on what else is in the queue [@bulk68, p. 92].

## A 200 response can carry half a failure
In a group save, the HTTP code speaks about the **request**, and not about the records. If the request is well formed, the response is 200, and each item carries its own success flag or its list of errors. The default is to go ahead with those that work; to undo everything when one fails, you have to ask for it, with `allOrNone` [@apirest68, p. 388].

```python rodar
TRANSIENT = {"UNABLE_TO_LOCK_ROW"}
status = 200
answers = [
    {"success": True, "errors": []},
    {"success": False, "errors": ["UNABLE_TO_LOCK_ROW"]},
    {"success": True, "errors": []},
    {"success": False, "errors": ["REQUIRED_FIELD_MISSING"]},
]
sent = ["SITE-1", "SITE-2", "SITE-3", "SITE-4"]

if status == 200:
    print("the hasty program: 4 saved")

outcome = {"saved": [], "retry": [], "fix": []}
for code, item in zip(sent, answers, strict=True):
    if item["success"]:
        outcome["saved"].append(code)
    elif set(item["errors"]) <= TRANSIENT:
        outcome["retry"].append(code)
    else:
        outcome["fix"].append(code)
print("the program that reads:", outcome)
assert sum(map(len, outcome.values())) == len(sent)
```

The hasty program counted four saves and got two wrong. The one that reads separates three outcomes. A lock conflict passes, and the same send may work in a little while. An empty required field will fail today and tomorrow: repeating it only spends quota. The last line is the most important. It checks that **everything** sent went somewhere.

The list of passing errors is your decision. The example treats only the lock conflict as passing. Start with a short list, and let the unknown fall into "fix", where a person will look. [aula:dlq] covers what to do with that pile.

# linhas
## Why following the address reads everything, and counting pages does not
The loop in the first pass has a single condition, `while address`. It is worth proving that it is enough, to know exactly what is being assumed.

::: teorema Complete reading
Suppose the server keeps three promises:
1. each record of the query is on exactly one page;
2. each page, except the last, carries the address of the next;
3. the number of pages is finite, and the last one carries no address.

Then the loop ends, and reads each record exactly once.
:::
::: demonstracao
Call the pages $P_1, \dots, P_m$. *Invariant:* at the start of turn $i$, exactly $P_1, \dots, P_{i-1}$ have been read, and the address points to $P_i$. It holds on the first turn, because the initial query returns $P_1$. If it holds on turn $i$ with $i < m$, the turn reads $P_i$ and, by promise 2, receives the address of $P_{i+1}$. So it holds on turn $i+1$. On turn $m$, by promise 3, there is no address, and the loop stops. $P_1, \dots, P_m$ have been read, once each. By promise 1, each record appeared once.
:::

Now the shortcut. It decides by the size of the page. Imagine two servers that answer the first call with 1,200 records. In the first, the query is over. In the second, the server chose to send fewer, and there are 1,300 more. Whoever looks only at the **size** receives the same information in both cases and makes the same decision. In one of them, it is wrong. No cleverness with the number fixes this, because the missing information is not in it. It is in the address.

The proof also shows where a correct reading can still fail: in promise 1. If records come and go during the reading, "the query" changes size, and the sources we read do not say what happens in each case. The defence is cheap: keep the identifiers in a set, compare the count with `totalSize` and, if they do not match, record the difference before deciding whether to start again.

## Two documents from the same house disagree, and only one has the right date
While preparing this lesson, we came across a contradiction that teaches more than the rule. How many open readings can one user have at the same time?

- The integration patterns guide, updated on 22 July 2026, says **ten**. The eleventh knocks out the oldest, and it recommends separate users for each integration [@sfpadroes68, p. 45].
- The summary of limits, updated on 18 December 2026, says there is **no limit**. The ten held until version 56.0; the removal applies to every version, and the result of a query stays available for two days [@limites2026, p. 10].

The second is newer, tells the story of the change and says explicitly that the old rule existed. It is the one this lesson trusts. The first is official too, carries the same version 68.0 on its cover and is wrong on this point.

How many integration users were created, and paid for, because of a limit that no longer exists? The advice to separate them is still good for another reason: with one user per system, you can tell who spent what and switch one off without bringing the others down. The conclusion survived, and the justification died. When the justification dies, someone has to decide again.

::: exemplo A limit's record card
**Limit:** open readings per user. **Value:** no limit. **Source:** summary of limits, p. 10, updated on 18 December 2026. **Read on:** 30 December 2026. **Known contradiction:** patterns guide, p. 45, says ten. **Who depends on it:** the newsletter's reading. **Read again:** at each release.
:::

## The repeat that arrives late
The external key solves the duplicate. What it does not solve is the **order**. The site sends the plan "family" and gets no response. The member changes to "single", and the new send gets ahead. Only then does the repeat of the first one arrive.

```python rodar
def deliver(sends, with_version):
    record = {}
    for version, plan in sends:
        if with_version and version <= record.get("version", 0):
            continue
        record = {"version": version, "plan": plan}
    return record["plan"]


in_order = [(1, "family"), (1, "family"), (2, "single")]
late = [(1, "family"), (2, "single"), (1, "family")]
cases = {"in order": in_order, "late": late}
for name, sends in cases.items():
    print(name)
    print("   key alone:", deliver(sends, False))
    print("   key and version:", deliver(sends, True))
```

```svg alt="The site sends the family plan, then single; the repeat of the first send, dashed, reaches the CRM last and wipes out the change" legenda="Time runs downwards. The dashed arrow left before the green one and arrived after it. With the key alone, whoever arrives last wins."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">The repeat arrives after the correction</text><text x="70" y="56" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">Site</text><text x="330" y="56" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">CRM</text><path d="M70 64V248M330 64V248" stroke="#a9b7c6"/><path d="M70 84L322 96" stroke="#6aaeff" stroke-width="3"/><path d="M314 90L326 96L314 101" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="196" y="80" fill="#6aaeff" font-size="15" text-anchor="middle">1: family</text><path d="M70 124L322 226" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M314 220L326 226L314 231" fill="none" stroke="#fb8b8b" stroke-width="3"/><text x="84" y="212" fill="#fb8b8b" font-size="15" text-anchor="start">1 again: family</text><path d="M70 150L322 150" stroke="#34d399" stroke-width="3"/><path d="M314 144L326 150L314 155" fill="none" stroke="#34d399" stroke-width="3"/><text x="226" y="142" fill="#34d399" font-size="15" text-anchor="middle">2: single</text><text x="16" y="276" fill="#e6edf3" font-size="15" text-anchor="start">The last to arrive won, and it was the oldest.</text></svg>
```

With the key, there is a single record, and it says "family". Every save was accepted, none duplicated anything, and the record is wrong. The repeat was idempotent, and it brought back an old value.

The second version keeps, beside the record, the **version** of the data that wrote it, and refuses whatever is no longer newer. The version has to be born with whoever owns the data: a counter or the time of the change on the site, and not the time of sending. In the repeat, the time of sending would be the latest, and the protection would reward precisely the late one.

In Salesforce, saving by key does not compare versions on its own: by the guide, a key found once leads to the update [@apirest68, p. 52]. The comparison can live in three places, each with its price:

| Where to compare | Gains | Costs |
|---|---|---|
| In the sending program | does not touch the CRM | one more read, and a gap between reading and saving |
| In a trigger in the CRM | holds for any origin | code on the platform, which spends from the ceilings in [aula:sflimites] |
| In a queue ordered by member | nothing arrives out of order | a new part, and one member's queue can get stuck |

There is also a standard way in HTTP. The client says "change it only if nobody has touched it since this date", with `If-Unmodified-Since`, and receives 412 if someone has [@apirest68, p. 11, 17]. The PATCH standard recommends this kind of conditional request when the change depends on the earlier state [@rfc5789, section 2]. The guide lists the header for reading and saving records one by one; we did not see in it the use for group saves.

[aula:mamensageiro] shows why duplicates and delays are inseparable in any network.

## Reconciling a file is a sum of three parts
Once the background load is over, there are **three** lists to fetch: those that worked, those that failed and those that were **not processed**. The third is the forgotten one. It appears when the task fails or is cancelled halfway. The guide asks you not to delete the original file until all three have been checked [@bulk68, p. 34].

$$ \text{sent} = \text{saved} + \text{with errors} + \text{not processed} $$

The order of the rows in the response is **not** guaranteed [@bulk68, p. 40]. Whoever matches result and send by position gives the errors to the wrong owner: the message "surname missing" goes to another person. The external key serves again, now to tie each answer to its send. It is the same part doing two jobs, and a good reason for every record sent to carry its own.

# quebre
## When the quota gets tight, everyone needs more
In the second week of November, the Museu do Boto went above 115,000 calls on three afternoons. Cecília, who looks after the integrations, was given the task of dividing the quota of 120,000 and did what seemed fair: she asked each area for the number it needed. Four answers came. Site, 34,000. Shop, 45,000. Box office, 6,000. The board's dashboard, 43,200. They add up to 128,200.

The first idea was to cut everyone in the same proportion. Before replying, she tested what would happen if someone asked for more than they need.

```python rodar
QUOTA = 120_000


def proportional(requests):
    factor = min(1, QUOTA / sum(requests.values()))
    return {n: round(p * factor) for n, p in requests.items()}


def common_level(requests):
    left, shares = QUOTA, {}
    queue = sorted(requests, key=requests.get)
    for position, name in enumerate(queue):
        equal = left // (len(queue) - position)
        shares[name] = min(requests[name], equal)
        left -= shares[name]
    return {name: shares[name] for name in requests}


honest = {
    "site": 34_000,
    "shop": 45_000,
    "box office": 6_000,
    "dashboard": 43_200,
}
inflated = honest | {"shop": 70_000}
for rule in (proportional, common_level):
    print(rule.__name__)
    print("   everyone honest:", rule(honest))
    print("   shop asks for 70,000:", rule(inflated))
```

```svg alt="With a proportional cut the shop receives 42,122 if honest and 54,830 if it inflates; at the common level it receives 40,000 either way" legenda="Compare the two bars in each pair. The difference between them is the prize for asking for more than you need."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="16" y="26" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">What the shop receives</text><rect x="16" y="40" width="12" height="12" rx="3" fill="#6aaeff" stroke="none"/><text x="34" y="52" fill="#6aaeff" font-size="15" text-anchor="start">asks for 45,000</text><rect x="190" y="40" width="12" height="12" rx="3" fill="#fb8b8b" stroke="none"/><text x="208" y="52" fill="#fb8b8b" font-size="15" text-anchor="start">asks for 70,000</text><text x="16" y="84" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Same cut for everyone</text><rect x="16" y="94" width="230" height="26" rx="3" fill="#6aaeff" stroke="none"/><text x="26" y="112" fill="#0f1419" font-size="15" text-anchor="start">42,122</text><rect x="16" y="126" width="300" height="26" rx="3" fill="#fb8b8b" stroke="none"/><text x="26" y="144" fill="#0f1419" font-size="15" text-anchor="start">54,830</text><text x="16" y="182" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Common level</text><rect x="16" y="192" width="219" height="26" rx="3" fill="#6aaeff" stroke="none"/><text x="26" y="210" fill="#0f1419" font-size="15" text-anchor="start">40,000</text><rect x="16" y="224" width="219" height="26" rx="3" fill="#fb8b8b" stroke="none"/><text x="26" y="242" fill="#0f1419" font-size="15" text-anchor="start">40,000</text><text x="16" y="282" fill="#e6edf3" font-size="15" text-anchor="start">At the top, inflating pays. Below, it does not.</text></svg>
```

Under the **proportional** split, the shop that tells the truth receives 42,122. The one that asks for 70,000 receives 54,830, more than it needed, and the excess comes out of the site, the box office and the dashboard. Whoever was honest pays for whoever inflated. Under the second rule, everyone rises together until each one reaches what it asked for or the water runs out. The shop receives 40,000 whether it asks for 45 or for 70. Lying does not pay.

::: teorema Asking for more does not help under the common-level rule
Under the common-level rule, whoever asks for $d_i$ receives $\min(d_i, \lambda)$, with the level $\lambda$ chosen to use up the quota $Q$ when the requests add up to more than it. If each one wants to come close to its own need $d_i$, nobody gains by declaring another number, whatever the others say.
:::
::: demonstracao
Fix the requests of the others. *Case 1:* when honest, $i$ receives $d_i$. That is its need, and nothing improves on it. *Case 2:* when honest, $i$ receives $\lambda < d_i$. If it declares $d' \ge \lambda$, the level $\lambda$ still uses up the quota, because $\min(d', \lambda) = \lambda$, and $i$ receives the same. If it declares $d' < \lambda$, it receives at most $d'$, less than before. No declaration brings it closer to $d_i$.
:::

In economics, the rule is called **uniform**, and the property has been known since a work by Yves Sprumont, from 1991. A note from 2024 sums up its standing: it divides as close to equality as possible without giving anyone more than they want, and does not reward whoever lies about their preference [@arribillaga2024, section 1]. In computing, it is called **max-min**, and has shared out processors and networks for decades. Ali Ghodsi and colleagues extended it to several resources and tell why the care matters. In one company, dedicated machines were given to whoever could prove high use. People started to put infinite loops in their code [@ghodsi2011, section 3]. The account comes from conversations with operators, and the authors present it as such.

### What the rule does not know
Cecília had an elegant sum and a poor result. The common level gave 40,000 to the dashboard and 40,000 to the shop, in November, when the shop keeps the museum going. The rule prevents the lie and ignores **importance**. Weights can be added, and then someone has to say that the shop is worth twice as much as the board. That sentence is not technical, and nobody would say it in a meeting.

She changed the question. Instead of "how much does each area need?", she went to look at **what** each call was asking. The dashboard had 5 screens, each asking every 10 seconds how many people were in the queue. That makes $5 \times 8{,}640 = 43{,}200$ a day, day and night, including while the museum is closed. The number the screens show changes every few minutes.

### Who made the dashboard, and for whom
Davi built the dashboard in two nights, in August. The director, Lourdes, had learnt from the press about a three-hour queue at the door of her own museum, and asked never again to be the last to know. He solved it, was praised in front of everyone, and nobody mentioned a quota, because nobody had told them it existed. The dashboard meets a serious need, and what is wrong with it is the interval.

The quota meeting would be on Thursday. Cecília had the list of consumption by system and three ways to use it.

Putting the list on the screen would settle it in five minutes. Everyone would see 43,200 beside the dashboard's name, and rightly so. Davi would hear it in front of the people who had praised him, and Lourdes would find out in public that her tool was squeezing the shop. Taking the quota proposal in without saying anything was also possible, and would hold back a fact that the other areas had a right to know. She chose to speak to Davi first, and to tell the meeting that she would. She wrote two messages.

To Davi, on Tuesday: "The dashboard solved a real problem, and I want it to carry on. It makes 43,200 calls a day, because each screen asks on its own every 10 seconds. I should have told you that there is a quota, and I did not. If one query a minute feeds all five screens, that is 1,440. Lourdes would see a number up to one minute old. Does that work? If it does, I will do it with you on Wednesday. On Thursday I need to show consumption by system, and I would rather show it with the fix already in and with your name on it."

To the areas, on the same day: "One reading system uses more than a third of the quota, and the reason is an interval that is too short. I am already talking to the person responsible. On Thursday I will bring the full list, with names and with what changes. Until then, nobody needs to cut anything."

With the change, the total drops to $34{,}000 + 45{,}000 + 6{,}000 + 1{,}440 = 86{,}440$. There is quota left over for every request, and the splitting rule she worked out went into the drawer, for the day when the shortage is real.

There is a price. For two days, the areas knew that there was a name and that it was being held back. Omar, from the shop, asked whether it was the board and whether that was the reason for the secrecy. If Davi had answered "I can't touch it", Thursday would have been worse than if the list had gone out on Tuesday. And the proposal depends on Lourdes accepting a delay of one minute, a decision that belongs neither to Cecília nor to Davi.

Research helps little with the choice and a good deal with the habit that made it possible. Tiago Espinha and colleagues interviewed six people who maintain programs tied to other companies' APIs and read the policies of four large providers. One of the recommendations is to keep usage data, to know who uses what and **speak directly to whoever is affected** [@espinha2014, section VI]. Six interviews are a beginning, and not a proof. On the side of queues, Behrooz Farkiani and colleagues studied independent clients that share a quota and cannot see one another. When a minimal amount of information about the joint use circulates among them, errors from excess fall by more than 90% compared with ordinary growing waits [@farkiani2025, section IV]. Those are programs, and not areas of a museum. The parallel belongs to this lesson: in both, the damage comes from each one deciding **without seeing the total**.

::: exercicio The area that asked for double
You look after the quota of a network of libraries. The events team asked for 40,000 calls; according to the log, it uses 9,000. The coordinator, who lost budget last year for having asked for what she spent, says in a low voice: "if I ask for 9, they give me 7".

Write what you answer her, and one change to the splitting rule that would make what she did unnecessary. Up to ten sentences in all.
:::
::: solucao
One possible answer: "I see why you asked for 40. Last year, asking for the right number cost you. The log shows 9,000, with a peak of 14,000 in May. I propose we write 9,000 with a right to 14,000 in May, and I will take the reason along with it. If it falls short at another time, what would the sign be?"

A change to the rule: start from **measured use**, and not from the request; split by the common level when there is a shortage; and guarantee in writing that whoever gives quota back can take it up again the following quarter without a new process.

**Marking, from 0 to 5.** Recognises the reason without calling it a lie (1). Puts the measured number and the peak into the conversation (1). The new rule removes the advantage of inflating (2). Deals with the fear of losing it for good, which is the cause (1).
:::

**One step up.** A principal notices that the museum discovered the quota on the day it ran short, and asks for every new system to be born with its own user, a forecast of consumption and a place where the two numbers appear side by side. A director looks back at August. She praised the speed of two nights and did not ask what the dashboard spent. Whoever receives praise like that learns what to tell next time, and the cost is unlikely to make the list.

## Insisting against a daily quota does not work at any rhythm
Growing waits with a random element, from [aula:retry], serve for failures that pass in seconds. A 24-hour quota does not pass in seconds. In Farkiani's study, with a hundred clients and more requests than the quota accepted, ordinary growing waits piled up more than two thousand errors from excess, against fewer than two hundred for the method that looks at the joint state [@farkiani2025, section IV]. There the quota refilled every minute. Here, slack returns only when yesterday's calls leave the window.

The right program tells two kinds of refusal apart. A passing failure: wait and repeat, with a maximum number of attempts. A spent quota: **stop**, tell a person, keep the work and resume at the time when the window frees up. The `Sforce-Limit-Info` header carries use and limit in every response [@apirest68, p. 12], and lets you brake earlier. A modest brake, for example suspending loads that can wait when use goes above 80%, protects those who cannot wait. The number belongs to this lesson; adjust it to your own peak.

The platform sometimes lets a little over the limit through, for paid organisations, up to a fixed barrier, and warns you not to count on it [@limites2026, p. 5]. It is a dangerous courtesy: a system that lives on tolerance does not notice that it has already gone over.

## The API version has a date of death already set
Each version is maintained for at least three years, with a year's notice. Numbers 31 to 40 lose support in Summer '27 and stop answering in Summer '28; requests to a retired version receive 410 [@apirest68, p. 18].

The provider can give early notice and the integration can still break on the last day. Espinha and colleagues tell that Google announced one year to leave a version of its maps, stretched it to three, and there were still people asking for a few more weeks. Twitter did it differently: it switched the old version off for an hour, on announced days, so that whoever had not read the notice would find out before the end [@espinha2014, section IV]. Souhaila Serbout's thesis, on public descriptions of APIs, found changes that break the client 2.44 times more frequent than those that do not [@serbout2025, p. 146]. These are descriptions in open repositories, many from young projects.

Run your own blackout. In the rehearsal environment, swap the old version for the newest one for a day and see who complains. What nobody noticed breaking in March does not become an emergency in June.

## The credential that dies of quiet
Authentication has gained a deadline. Since 4 November 2026, in production, the refresh token expires after 30 days without use. The announcement itself asks for attention to integrations that seldom run [@winter27]. A monthly load that runs on the 1st is idle for 31 days after each month of 31 days. It runs well on 1 May, after April's 30 days, and fails on 1 June, with an error that says nothing about the calendar.

The ways out are to rehearse the renewal every week, with no load, or to use a form of authentication that does not depend on a stored token. [aula:sfacesso] covers who that credential belongs to and what it can see.

# agora
## Exercises, from the call to qualification
::: exercicio 1. Count before choosing
A bookshop wants to send 18,000 prices to the CRM every night. The edition is Enterprise, with 30 licences of 1,000 calls, and the other systems use 96,000 a day. How many calls are left? How many does the load spend with single records, with groups of 200 and with composite requests of five groups? Is there an option that does not fit?
:::
::: solucao
Quota: $100{,}000 + 30 \times 1{,}000 = 130{,}000$. That leaves 34,000. One per call: 18,000, which fits. Groups of 200: 90. Composite: 18. All of them fit the day's sum.

Single records spend more than half of what is left. If the load fails halfway and starts again from the beginning, it can come close to 36,000 and break the quota. Fitting on a day without failures is not fitting.
:::

::: exercicio 2. When it fits again
The quota is 10. There were 4 calls at 9 a.m., 3 at 2 p.m. and 3 at 8 p.m. on Monday. You need to make 5 at once. What is the first possible time? And if 4 are enough?
:::
::: solucao
After 8 p.m. on Monday, the window has 10. At 9 a.m. on Tuesday 4 leave, and 6 remain used: 4 fit. At 2 p.m. another 3 leave, and 3 remain used: 7 fit. For 5 at once, **2 p.m. on Tuesday**. For 4, **9 a.m. on Tuesday**.

One call fewer brings it forward by five hours. Splitting the work into smaller pieces does not save quota, and may save waiting.
:::

::: exercicio 3. The version that protects
In the program with the late repeat, someone swaps the condition `version <= current` for `version < current`. What changes when the **same** version arrives twice? And if two people, in different systems, create version 2 with different contents?
:::
::: solucao
With `<`, the repeat of the same version is saved again. If the content is equal, the result does not change, but the save happens: it spends, fires triggers and alters the modification date.

With two different versions 2, the rule `<=` keeps the one that arrived first, and `<` keeps the last. Both lose a change without warning. The number gives an order only when **one** system owns the data. With two owners, you have to decide who is in charge of each field, the subject of [aula:mestreerp].
:::

::: exercicio 4. The worst delay with a ceiling
With a wait that doubles from $w$ and a ceiling $m$, prove that the delay never goes above $m$, and give a limit for the number of questions in a load of duration $T$.
:::
::: solucao
The question that discovers the end came after a wait of at most $m$, and the previous one happened before the end. So the end lies inside that wait, and the delay is less than $m$, or at most $w$ if the first question already discovers it.

Reaching the ceiling takes at most $\lceil \log_2(m/w) \rceil$ questions. After that, each one covers $m$. The total is at most $\lceil \log_2(m/w) \rceil + \lceil T/m \rceil$. With $w = 1$, $m = 15$ and $T = 240$: $4 + 16 = 20$. The program measured 19.
:::

## A case with more than one defensible answer
::: exercicio Qualification: the box office wants it straight away
The museum approved the box office's nightly load by file. A month later, Teresa, from the box office, writes: "I need each visit to appear in the CRM straight away". The facts:

- There are 40,000 updates a day, with a peak of 9,000 between 2 p.m. and 3 p.m. In an ordinary month, the other integrations use 48,240: the 90,000 of before, with the dashboard already fixed. The quota is 120,000.
- The CRM team says nobody opens a visitor's record on the same day, "as far as I know".
- Teresa says, in private, that twice the nightly load failed and she found out only at 10 a.m., through a complaint.
- Going record by record costs 1 day. Groups every five minutes, 3 days. Fixing the load and the failure notice, 2 days.

Write a one-page recommendation, with what you would ask Teresa first.
:::
::: solucao
**The request and the pain are different.** "Straight away" is the solution Teresa imagined. What happened was a failure she learnt of late, through someone else. The question is: "on those two occasions, what did you need to have known, and by what time?". She may also have a need she has not mentioned; for example, someone at the door who looks up the record.

**Record by record.** $40{,}000 + 48{,}240 = 88{,}240$. It **fits** the quota, and whoever refuses it for that reason got the sum wrong. But it takes more than half of what was left, and a complete repeat after a failure would no longer fit. It also spreads 9,000 saves over one hour, each one setting off the object's automations.

**Groups every five minutes.** There are at most 288 rounds a day. At the peak, 750 records per round fit into 4 groups, or into one composite request. With one composite per round, that is at most 288 calls a day. The data is up to five minutes old, and a failure shows in five minutes, and not the next morning.

**Fixing the load and the notice.** If the pain is only about knowing of the failure, this solves it in 2 days. A notice at 10.30 p.m., with the name of who acts, and the check of the three parts.

**This lesson's recommendation:** the notice this very week, in any scenario, because the two incidents were real. Then the five-minute groups **if** the answer from Teresa or from the door shows someone who uses the data on the same day. Also defensible: stop at the notice and review in 60 days, with a measurement of how many records are opened on the day of the visit. The CRM team's "as far as I know" is a guess, and the access log can replace it with a number.

**What would change it:** an offer at the door that depends on the record, or a smaller quota.

**Criteria, from 0 to 10.** Asks about the need before comparing techniques (2). Redoes the sum and admits that record by record fits (2). Sizes the peak, and not only the day (1). Proposes the failure notice as an item of its own (2). Gives a condition and a date for review (1). Treats the private account with care: uses the fact and does not expose the person (1). Says what would change it (1).
:::

## A piece of research that fits into one term
**Question.** When a provider changes a published limit, how long does it take for the provider's own documents to stop carrying the old value?

**Method.** Choose five platforms with dated documentation and list 50 limits. At each release, record the value in every official document from the same house. Measure how many disagree and for how long. The case of the ten cursors goes in as the first.

**Why it matters.** Teams design systems on top of these numbers, and an old contradiction costs licences, code and meetings.

**Threats.** You see only the current version of each document; without your own copy at each release, the history is lost. The five platforms do not represent the others. And "disagree" needs a rule: an old value quoted as history does not count.

**Care.** Read the open pages one by one, respect those that refuse automatic reading and publish the spreadsheet with date and page.

# lembrar
## What is firm, what is reasonable and what is a bet
**Firm.** The rules on pages, quota, saving by key and end of version, in the guides for version 68.0 and in the summary of limits of 18 December 2026, read on 30 December 2026. The four proofs in this lesson, within the assumptions written down. That a running window can break with three identical calendar days.

**Reasonable, with a known limit.** That clients who see the joint use make fewer errors: this comes from an emulation, with a short load and no daily quota. That incompatible changes are common in APIs: this comes from public descriptions, and Salesforce was not studied separately. That it helps to talk to whoever uses the service: this comes from six interviews and from reading four policies.

**A bet by this lesson.** That a technical fix made before the meeting preserves trust better than a list on the screen. It is a judgement, with a price that the scene showed. With someone who had already been warned three times, the choice would be different.

How far we read. The works in this lesson were read in part, and each note in Sources says which parts. We found no open copy of Sprumont's work of 1991; what we say about it comes from the 2024 note that sums it up, and the proof belongs to this lesson. We made no call to a real organisation.

## Where the discussion is open
**Does a quota in calls measure the right thing?** A composite request with 1,000 records and a reading of one row cost the same, one call. The count encourages batching, and that is good. It also hides the work: whoever batches well can overload the database without showing up in the report. Other platforms charge by the weight of the request. We did not find, in this search, a study that compares the effect of the two forms on the behaviour of people who write programs. It could be done with usage logs before and after a change of rule, and the threat is that a provider tends to change several things at once.

**Who decides the weights?** The common-level rule resists inflated requests when everyone is worth the same. With weights, the dispute moves elsewhere: instead of inflating the number, people inflate the importance. In the literature we read, weights are given as input [@ghodsi2011, section 1]. Inside a company, they are the subject.

**Programs that decide on their own how much to call.** With AI agents connected to the CRM, consumption stops following the clock and starts following the conversation. Design by timetable, which held up this whole lesson, becomes less safe. One direction is to give each agent its own quota, with the cut on this side, as in [aula:limiteagente].

## What would make this lesson change its mind
If Salesforce starts to answer 429 with a waiting time, the section on the error code loses its reason. If the documentation comes to say that a reading is a photograph of the starting moment, the check by identifier becomes an excess of care. And a measurement in a real organisation showing Bulk API taking hours for 40,000 rows would change the choice for the museum's night.

## For Monday
1. List the systems that call your organisation, with user, API version and owner. Those without an owner are the first finding.
2. Take the largest 24-hour window of the last month. Compare that window with the quota, and not the average.
3. For each load, answer: if it starts again from zero, does it still fit?
4. Look in the code for whoever decides the end of the reading by the size of the page.
5. Find a save that could arrive late and ask where the version would come from.
6. Find out what your program does on receiving 403 with `REQUEST_LIMIT_EXCEEDED`.
7. If one system spends too much, talk to whoever made it before putting the list on the screen, and tell the other areas that you are talking.

Item 6 fits into an afternoon and tends to give the most uncomfortable answer: in many programs, nobody knows.
