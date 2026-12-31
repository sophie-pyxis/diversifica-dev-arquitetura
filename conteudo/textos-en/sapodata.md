# ideia
## What the copy promises, said precisely
"The screen is in sync with SAP" is a sentence nobody can test. If a delivery changes at 10:00:00 and the screen changes at 10:00:03, there were three seconds in which the two disagreed. Is that a fault? It depends on what was promised.

One possible promise, and one you can test, speaks of what happens when the source settles.

::: definicao Convergent copy
A copy **converges** to the source if, for each item, the following holds: when the item stops changing, its copy becomes equal to the source after a finite time, and stays equal. An item deleted at the source has to end up absent from the copy.
:::

This is the convergence condition Andreas Andreakis uses to study replicas built from queries alone, with no access to the database's change log [@andreakis2026b, p. 5]. Notice what it leaves out. It gives no deadline. It does not say that two deliveries shown together existed together at any moment. And it does not promise the history: if delivery 88 went through 5, 9 and 6 jars, the copy may never show the 9.

That last absence is the one people forget most. **Whoever fetches the current state does not recover the path.** One read on Monday and another on Wednesday do not say whether a change was made and undone on Tuesday, and no amount of care in the program solves it, because the answers received are identical in both cases [@andreakis2026b, p. 1 and 2]. For Cássia's screen, it makes no difference. For an audit of who altered the quantity, the whole design of this lesson is the wrong one, and the question should go to SAP's own change history.

| Question from the person using it | What has to be promised | Does this design serve? |
|---|---|---|
| How many jars do I pick now? | convergence, with a short deadline | yes |
| Do 88 and 89 fit in the van together? | both read at the same instant | only with extra care |
| Who changed 88, and how many times? | the full history | no |

## OData is a way of asking, and it leaves choices to each service
OData is an OASIS standard on top of HTTP. It defines how to name a set, how to filter, choose fields and sort, and the format of the answer. Version 4.01 of the protocol part dates from April 2020 [@odata401].

The idea of walking through a list by following an address that came in the answer is older. In the thesis in which he described the REST style, Roy Fielding placed among the constraints of the uniform interface that the client moves on through the paths the server itself offers [@fielding2000, section 5.1.5]. `@odata.nextLink` is a concrete case. Whoever follows the address does not need to know how the server cuts the pages, and the server can change the cut without breaking anyone.

What surprises a first reader of the standard is the number of "may"s. Several capabilities that look like part of OData are optional, and each service declares the ones it has:

| Capability | What the standard says | Question for the SAP team |
|---|---|---|
| Page size | the client suggests, and the service may use another | how many items come per page? |
| Reading a single instant, across several pages | optional; a service without it must refuse the request | is the list a photograph or a walk? |
| An address for changes | optional, requested in the first call | can we ask only for what changed? |
| A call back when something changes | optional | do you offer it, or do we use events? |

The four rows come from sections 8.2.6, 8.2.8 and 11.3 [@odata401]. "The API is OData" answers little. The answers to the third column decide the design.

## A notice and the data are two different events, and SAP publishes both
SAP's study material separates a **notification event**, which carries little more than the code, from a **data event**, which carries the content. Its example of the first is the business partner in S/4HANA Cloud: the body has only the number, and the page tells you to call the API for the rest. Its example of the second is a vehicle register, with dozens of fields [@sapeventos].

Why give notice with so little? The lesson [aula:eventos] treats the choice in depth, including the point at which the balance tips. Two consequences matter here. The small notice forces a fetch, and the fetch spends the ceiling on calls. In return, it does not carry a value that grows old in the queue.

## What stays in the neighbouring lessons
The choice between RFC, IDoc, OData and an event is in [aula:sapinterface]. Recognising a repeated document is in [aula:sapidoc]. Copying millions of lines, and knowing whether that is permitted, is in [aula:sapextrair]. The overnight comparison between the two sides has a whole lesson, [aula:reconciliar]. This one keeps a single piece: **keeping a small copy up to date, with pages, notices and a limited number of calls.**

# imagine
The choir's envelopes get two things right. You do not need to know how many there are, and the end is a written fact rather than an impression.

They hide that the collection changes while you go through it. The envelopes sit still on the table. The pages of an API are put together when you ask, one at a time. Someone can take a song out of envelope 2 after you have read number 1, and the ones behind it move one place forward.

And the note hides who wrote it. "Number 8 has changed" may have been written by someone who is *about to* change number 8 and has not done it yet. If you run to the folder, you find the old version and come back satisfied. The note works only if it was written after the swap, and the reader has no way to check that on the paper.

# preveja
## "Page 2 means skipping the items on page 1"
This is the most common guess from anyone who has built a screen with pages. It works in the tests, because in the tests nobody touches the table.

The program reads five deliveries in pages of two, in two ways. In the first, the next page is a **position**: skip the ones I have read. In the second, it is a **key**: bring the ones that come after the last one I read. In the middle of the read, someone deletes 88 or creates 87.

```python rodar
def by_position(table, skip, size):
    rows = sorted(table)[skip : skip + size]
    return rows, skip + len(rows)


def by_key(table, after, size):
    rows = [k for k in sorted(table) if k > after][:size]
    return rows, rows[-1] if rows else after


def read(page, start, change):
    table, seen, point = {88, 89, 90, 91, 92}, [], start
    while True:
        rows, point = page(table, point, 2)
        if not rows:
            return seen
        seen += rows
        change(table, len(seen))


def apaga(table, count):
    if count == 2:
        table.discard(88)


def insert(table, count):
    if count == 2:
        table.add(87)


for name, change in [("delete 88", apaga), ("create 87", insert)]:
    print(name)
    print("  by position:", read(by_position, 0, change))
    print("  by key:     ", read(by_key, 0, change))
```

By position, deleting 88 makes **90 disappear**. It never changed, never left SAP and produced no notice at all. It is the worst kind of omission: nothing, in any record, points to it. Creating 87 has the opposite effect and repeats 89, which does no harm to a program that writes by key.

```svg alt="Five deliveries in a row; after 88 leaves, 90 moves to position 2, and whoever skips two starts again at 91" legenda="Compare the two rows. The yellow line marks the position, which stayed still while the deliveries moved."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">88 leaves after page 1</text><text x="20" y="62" font-size="15" text-anchor="start" fill="#a9b7c6">before</text><rect x="86" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">88</text><rect x="147" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="173" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">89</text><rect x="208" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#4b5b6e" stroke-width="2"/><text x="234" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">90</text><rect x="269" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#4b5b6e" stroke-width="2"/><text x="295" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">91</text><rect x="330" y="42" width="52" height="32" rx="8" fill="#17202c" stroke="#4b5b6e" stroke-width="2"/><text x="356" y="64" font-size="15" text-anchor="middle" fill="#e6edf3">92</text><text x="20" y="122" font-size="15" text-anchor="start" fill="#a9b7c6">after</text><rect x="86" y="102" width="52" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112" y="124" font-size="15" text-anchor="middle" fill="#e6edf3">89</text><rect x="147" y="102" width="52" height="32" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="173" y="124" font-size="15" text-anchor="middle" fill="#e6edf3">90</text><rect x="208" y="102" width="52" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="234" y="124" font-size="15" text-anchor="middle" fill="#e6edf3">91</text><rect x="269" y="102" width="52" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="295" y="124" font-size="15" text-anchor="middle" fill="#e6edf3">92</text><path d="M205 88V150" stroke="#facc15" stroke-width="3" stroke-dasharray="6 4"/><text x="205" y="172" font-size="15" text-anchor="middle" fill="#facc15">skip 2: starts again here</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#fb8b8b">90 dropped to position 2 and was skipped.</text><text x="200" y="232" font-size="15" text-anchor="middle" fill="#34d399">“After 89” would find 90.</text></svg>
```

The standard tells the service to keep a stable order between requests that use `$top` and `$skip` [@odata401, sections 11.2.6.3 and 11.2.6.4]. A stable order does not save 90. The order stayed the same; what changed was the set.

This reaches SAP through a field on a screen. In the OData V2 adapter of SAP Integration Suite, leaving *Page Size* blank lets the server's paging apply, with the `__next` address. Filling it in with a number switches to paging by the client [@sapodatav2]. The documentation does not call this a risk. Whoever fills in the field "to go faster" has changed mechanism without knowing it. If the request then uses a position, which is what you would expect of client-side paging in OData, the read is exposed to 90's disappearance. Check the call log for `$skip`.

And does `$skiptoken` guarantee reading by key? **No.** Its content is the service's business, and the standard says only that it is opaque [@odata401, section 11.2.6.7]. A service may well keep a position in there. It is a question for whoever wrote it, and a five-minute test: start a read, delete an item from the page you have already read, carry on and see whether anyone is missing.

## "I read only what has a change date later than the last one"
The second guess avoids the full list. You keep the latest date seen, and next time you ask for whatever came after it. SAP publishes an example of this design for Integration Suite: the filter uses `gt`, "greater than", against the most recent timestamp of the previous batch, and the mark is saved only at the end, so that a failure repeats instead of losing [@sapdelta].

Saving the mark at the end is right. The danger lives elsewhere. The date is chosen *before* the write finishes, and writes finish out of order.

```python rodar
changes = [
    ("88", 100, 101),
    ("89", 103, 104),
    ("90", 102, 109),
    ("91", 104, 111),
]


def visible(now):
    return [(e, c) for e, c, saved in changes if saved <= now]


def collect(overlap):
    mark, found, reads = 0, set(), 0
    for now in (105, 110, 115):
        new = [(e, c) for e, c in visible(now) if c > mark - overlap]
        reads += len(new)
        found |= {e for e, _ in new}
        mark = max([mark, *(c for _, c in new)])
    return sorted(found), reads


for overlap in (0, 5):
    found, reads = collect(overlap)
    print("overlap", overlap, "found", found, "in", reads, "rows")
```

Delivery 90 took timestamp 102 and became visible only at instant 109. At 105, the read had already moved the mark to 103. At the next read, 102 is not greater than 103, and 90 stays out for good. An overlap of 5 brings it back, at the price of reading again: 9 rows instead of 3.

How large should the overlap be? As large as the slowest write, and nobody guarantees that number. In the views SAP prepares for extraction by timestamp, the interval is 30 minutes when nobody chooses another [@saplearncds]. So the overlap reduces the problem and does not end it. And there is one omission no overlap covers: **a deleted delivery no longer has a row, so it has no date** [@andreakis2026b, p. 1 and 16]. SAP's example reads run logs, which only accumulate, and there the design fits well. Taken to deliveries, which change and vanish, it needs company. The technique is in [aula:incremental].

# rodar
## Fetch less without showing an old value
The screen spends one fetch per notice. That is 6,000 a day, against a ceiling of 10,000. When the same delivery changes several times in a few minutes, most of those fetches are waste: only the last one matters.

The way out is to **group**. A notice arrived for 88? Mark 88 and wait a little. Later notices for it do not open another fetch, because the one already marked will bring the newest state in any case. The sum for the gain fits on one line.

::: teorema How many fetches remain when notices are grouped
If the notices for a delivery arrive at random, on average one every $m$ minutes, and the fetch happens $w$ minutes after the first notice in each group, the share of notices that turns into a fetch is $\dfrac{1}{1 + w/m}$.
:::
::: demonstracao
Look at one cycle: from the opening of one group to the opening of the next. It starts with a notice, which opens the wait of $w$ minutes. During the wait, on average $w/m$ notices arrive, and none opens a fetch. Once the wait closes, the next notice opens a new group. As the arrivals have no memory, the time already gone changes nothing. Each cycle therefore has one fetch and, on average, $1 + w/m$ notices. The cycles are independent and alike, and the long-run ratio is the ratio of the averages.
:::

At Aroeira, 10 notices a minute come from about 40 deliveries being picked, which gives one notice every 4 minutes per delivery. The program compares the sum with a random draw. In the second table, it measures the alternative with no notices: asking for the whole list, in 12 pages, from time to time.

```python rodar
import random
from math import exp


def simulate(mean, window, days=400):
    draw, t = random.Random(7), 0
    free = notices = fetches = 0
    while t < days * 600:
        t += draw.expovariate(1 / mean)
        notices += 1
        if t >= free:
            fetches += 1
            free = t + window
    return fetches / notices


print("wait       sum    draw     fetches/day")
for window in [0, 0.5, 2, 5]:
    share = 1 / (1 + window / 4)
    drawn = simulate(4, window)
    print(f"{window:4} min    {share:.2f}   {drawn:.2f}     {6000 * share:5.0f}")

print("ask every  active list    pages/day")
for wait in [1, 5, 15, 60]:
    x = wait / 4
    active = (1 - exp(-x)) / x
    toda = (5960 + 40 * active) / 6000
    print(f"{wait:4} min    {active:4.0%}   {toda:.1%}    {12 * 600 // wait:5}")
```

**Waiting 2 minutes cuts a third of the fetches.** Waiting half a minute cuts 11%. The gain depends on changes coming in bursts. If each delivery changed once a day, the wait would save nothing and only delay the screen.

Is the assumption of "at random" optimistic or pessimistic? In real picking, the touches come in clusters: a person scans five items in a row. With bursts like that, grouping saves more than the sum promises. Measure your own intervals before you choose.

## The average that hides the forty that matter
Look at the middle column of the second table. Asking every 15 minutes, the list is 99.5% right. It looks excellent, and it costs 480 pages a day, twelve times fewer than the notices.

Now look at the first column. **Of the 40 deliveries being picked, only 26% are right at any given instant.** The other 5,960 are standing still and inflate the average. Cássia works all day inside the 40.

The column comes from a short sum. If the item changes at random, on average every $m$ minutes, the chance that it has not changed since the last read, made $u$ minutes ago, is $e^{-u/m}$. The average of that between one read and the next, with an interval of $T$, is

$$ F = \frac{1 - e^{-T/m}}{T/m} $$

Junghoo Cho and Hector Garcia-Molina studied this question for copies of web pages, with their own measures of how fresh a copy is and data from 270 sites followed for more than four months [@cho2000]. The derivation above belongs to this lesson. What we take from them is a matter of method: before you say the copy is "99% up to date", say **up to date for whom**. An honest indicator for this screen measures only the open deliveries.

## How long the queue lasts with nobody listening
If the screen goes down on Friday, the notices wait in the queue. Until when? The documentation of Event Mesh, in Integration Suite, gives the missing numbers: each message may be up to 1 MB, and all the queues together share 2 GB [@sapmesh].

| Type of notice | Assumed size | Fit in 2 GB | At 10 a minute, it lasts |
|---|---|---|---|
| only the code | 1 KB | 2 million | 139 days |
| with the delivery's data | 100 KB | 20,000 | 33 hours |

The sizes are assumptions of this lesson. Measure your own. The sum shows an advantage of the small notice that rarely appears in the comparison: **it buys time**. With data inside, one idle weekend already loses messages. Since the space belongs to all the queues, another team's forgotten consumer spends yours too.

After the return, haste has a limit. Three idle hours pile up 1,800 notices. The ceiling leaves 3,988 free fetches a day beyond the plan's 6,012. You can catch up on the same day, if the pace of recovery does not bring SAP down. If you group the notices by delivery before fetching, the 1,800 become at most as many fetches as there were deliveries touched.

# linhas
## The four conditions that get the copy there
The first pass gave the recipe: start listening, load, handle the notices. What is missing is *when* it works. There are four conditions, and removing any one of them breaks the result.

::: teorema Load plus notices converge
Start with an empty copy. Suppose that:

1. **Listen first.** Listening is on before the first page is read.
2. **Notice after.** Every change made after listening starts produces at least one notice, which is delivered at some point, and the fetch made because of it already sees the change. No later read goes back to showing an older state.
3. **One at a time, per item.** For each delivery, the read and the write of one request finish before the read of the next one starts.
4. **Complete reading.** The load returns every delivery that existed, without interruption, from its start to its end, and a fetch that does not find the delivery removes it from the copy.

If a delivery stops changing, its copy becomes equal to the source after a finite time.
:::
::: demonstracao
Fix one delivery and look at its last change.

*The change came after listening started.* By condition 2, there is a notice, and its fetch reads the final value. By 3, no older read is written after it. Later reads also find the final value. The copy ends up right, even if the last change was a deletion, by condition 4.

*The change came before listening started.* Then, by condition 1, it came before the first page. If the delivery exists, it stood still for the whole load, and condition 4 guarantees that it was read, with the final value. If it does not exist, no read brought it, and the copy began empty. Late notices cause fetches that confirm the same state.
:::

The theorem belongs to this lesson and was made for this design. It has far more general relatives. In Netflix's DBLog, the read of the table is bracketed by two marks in the change log, and the rows that changed between them are thrown out of the read, so that the log wins [@andreakis2020, p. 4]. In 2026, the same author isolated what any design of this kind has to meet: each item read has to reflect the source at **some** point inside the bracket, and a single photograph of the whole table is not needed [@andreakis2026a, p. 6 and 8]. The proof was checked by computer. Our case is poorer, because the notice carries neither value nor position. In exchange, we fetch the current state, and the order of the notices stops mattering.

The program tests the first two conditions by brute force. It builds every possible order of five steps: start listening, read the page, change the delivery, send the notice and start handling.

```python rodar
from itertools import permutations


def run(order):
    sap, copied = 5, None
    listening, handling, queue = False, False, 0
    for step in order:
        if step == "L":
            listening = True
        elif step == "P":
            copied = sap
        elif step == "M":
            sap = 6
        elif step == "A" and listening:
            queue += 1
        elif step == "T":
            handling = True
        if handling and queue:
            copied, queue = sap, 0
    return copied == sap


def count(rules):
    right = total = 0
    for order in permutations("LPMAT"):
        if all(order.index(a) < order.index(b) for a, b in rules):
            total += 1
            right += run(order)
    return f"{right} of {total}"


LISTEN_FIRST = [("L", "P"), ("P", "T")]
LOAD_FIRST = [("P", "L"), ("L", "T")]
print(
    "listen, load, notice after: ",
    count([*LISTEN_FIRST, ("M", "A")]),
)
print(
    "load, listen, notice after: ",
    count([*LOAD_FIRST, ("M", "A")]),
)
print(
    "listen, load, notice before:",
    count([*LISTEN_FIRST, ("A", "M")]),
)
```

With listening first and the notice after, all 10 orders come out right. With the load first, one fails: the one in which the change and the notice fall in the interval between reading and listening. **One in ten is the kind of fault that passes the tests.** In the third row, with the notice leaving before the change, half of them fail.

## Line 2
**The address of the next page can expire.** If the service offers reading at a single instant and you asked for it, each address points at a stored photograph. When the photograph no longer exists, the service answers 410 or 404 [@odata401, section 8.2.6]. A reader that treats 404 as "the list is over" ends the load halfway, with no error. In the middle of a list, any answer other than 200 means **start again**, and never **finished**.

## Line 6
**Two numbers, two uses.** In CloudEvents, `source` and `id` together identify the notice, and a resend may repeat both [@cloudevents]. They serve to recognise a repeat. In this design, though, repeating does no harm: the fetch returns the current state, and writing it again gives the same result. Keeping a list of notices already seen saves calls, and corrects nothing. If one day it gets in the way, by growing too large or losing a mark, it can go without risk to the value of the copy.

That changes when handling does more than write. If each notice prints a label, repeating wastes paper, and recognising repeats becomes compulsory again.

## Line 9
**The answer may be "not now".** The 503 and 429 codes often carry the `Retry-After` header, which says how long to wait, in seconds or as a date [@rfc9110, section 10.2.3]. Respect the number when it comes. When it does not, wait longer each time, with a random part, as in [aula:backoff]. What changes here is the sum for the ceiling: every new attempt is also a call. One hour of slow SAP, with three attempts per notice, uses 1,800 fetches where the plan expected 600. Reserve that in the ceiling, or the bad day ends with the screen stopped by its own orders.

## Line 12
**Using the address as it came has a security consequence.** The program will call any address the answer brings, password included. Check that it stays on the same server before you follow it. The standard requires you to leave the content alone; it does not require you to trust the destination. This recommendation is ours.

## Line 14
**"One at a time, per item" is the easiest condition to lose.** It comes free while there is a single program. On the day the queue grows, someone turns on a second reader, and condition 3 falls without anyone touching the code that fetches.

```svg alt="SAP goes from 6 to 7. Reader A reads 6 and is slow; reader B reads 7 and writes at once; A writes 6 last" legenda="Time runs from left to right. Follow the two lines that go down to the copy: the red one arrives later and carries the old value."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">SAP</text><text x="20" y="98" font-size="15" text-anchor="start" fill="#6aaeff">Reader A</text><text x="20" y="168" font-size="15" text-anchor="start" fill="#c084fc">Reader B</text><text x="20" y="238" font-size="15" text-anchor="start" fill="#a9b7c6">The copy</text><rect x="110" y="10" width="60" height="30" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="140" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><rect x="230" y="10" width="60" height="30" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="260" y="31" font-size="15" text-anchor="middle" fill="#e6edf3">7</text><rect x="130" y="80" width="222" height="30" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="241" y="101" font-size="15" text-anchor="middle" fill="#e6edf3">read 6, slow</text><rect x="246" y="150" width="62" height="30" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="277" y="171" font-size="15" text-anchor="middle" fill="#e6edf3">read 7</text><path d="M140 42V78" stroke="#6aaeff" stroke-width="2.5"/><path d="M256 42V76" stroke="#c084fc" stroke-width="2.5" /><path d="M256 114V148" stroke="#c084fc" stroke-width="2.5"/><rect x="270" y="220" width="46" height="30" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="293" y="241" font-size="15" text-anchor="middle" fill="#e6edf3">7</text><rect x="334" y="220" width="46" height="30" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="357" y="241" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><path d="M293 182V218" stroke="#34d399" stroke-width="2.5"/><path d="M346 112V218" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="284" font-size="15" text-anchor="middle" fill="#fb8b8b">The last write came from the older read.</text></svg>
```

```python rodar
from itertools import permutations


def run(order, use_version):
    sap, copied, fetched = (1, 5), (1, 5), {}
    for step in order:
        if step == "C2":
            sap = (2, 6)
        elif step == "C3":
            sap = (3, 7)
        elif step[0] == "f":
            fetched[step[1]] = sap
        else:
            new = fetched[step[1]]
            if not use_version or new[0] >= copied[0]:
                copied = new
    return copied == sap


rules = [
    ("C2", "fA"),
    ("C2", "C3"),
    ("C3", "fB"),
    ("fA", "wA"),
    ("fB", "wB"),
]
steps = ["C2", "C3", "fA", "wA", "fB", "wB"]


def possible():
    return [o for o in permutations(steps) if all(o.index(a) < o.index(b) for a, b in rules)]


orders = possible()
for use_version in (False, True):
    wrong = [o for o in orders if not run(o, use_version)]
    print(
        "compares version:",
        use_version,
        "| wrong:",
        len(wrong),
        "of",
        len(orders),
    )
    if wrong:
        print("  example:", " ".join(wrong[0]))
```

Of the 10 possible orders, one ends with the old value written last. And nobody will correct it: no new notice is on the way. There are two repairs:

- **Divide by delivery.** Every notice for 88 goes to the same reader. Nothing changes in the program that fetches.
- **Compare versions.** The copy keeps the version of the row and refuses an older one. It needs a number that only grows, per delivery.

The second looks like a job for the **ETag**, the label the service gives to the state of an item. It is not. The ETag changes when the item changes [@odata401, section 11.4.1.1], but two ETags can be compared only as equal or different. They do not say which is newer. To put them in order, look for a version field or a change date, with the caveat that two changes in the same second tie.

The ETag serves another economy. With `If-None-Match`, you ask "has it changed since this label?", and the 304 answer comes without the body [@rfc9110, sections 13.1.2 and 15.4.5]. It saves bandwidth. It does not save a call: the request was made and, unless the service has a different rule, it counts towards the ceiling.

## A delivery is several rows, and they may not match
The example fetches one number. A real delivery has a header and items. If the screen fetches the header in one request and the items in another, it can put together a delivery that never existed: the header from before the correction with the items from after it.

With `$expand`, header and items come in the same request. That narrows the window and does not prove, on its own, that everything came from the same instant. The guarantee in the standard is isolation, `Isolation: snapshot`, which is optional; a service that does not offer it must refuse the request with 412 instead of pretending [@odata401, section 8.2.6]. It is a good property to test: ask, and see whether 412 comes.

Yue Zhuge and colleagues described the family of this problem in 1995. When the source announces a change and the warehouse goes back to query it to work out the result, the query already finds another state, and the calculation comes out wrong. Their algorithm makes extra compensating queries [@zhuge1995]. The screen in this lesson escapes because it **replaces** the whole delivery. If it added up differences ("88 gained 1 jar"), it would fall into the trap. Hence a design rule: *after a notice with no data, replace the full record; never add.*

## The version of OData changes what lands in your hands
A reader written for version 4 does not read version 2, and SAP has services in both. The differences that hurt most are not in the address:

| | Version 2 | Version 4.01 |
|---|---|---|
| Where the list is | `d.results` | `value` |
| Next page | `__next` | `@odata.nextLink` |
| Decimal number | text, such as `"0.10"` | a number, or text if the client asks |
| Date | text with milliseconds since 1970 | a date in a readable format |
| What changed since last time | the page we read does not describe it | an address for changes, optional |

The rows come from the two official formats [@odatav2json; @odatajson]. A decimal as text looks like a whim. It protects the weight and the price from floating-point rounding, as long as you do not undo it on the first line of the reader:

```python rodar
import json
from datetime import UTC, datetime
from decimal import Decimal

answer = """{"d": {"results": [
  {"id": "88", "weight": "0.10", "day": "/Date(1796083200000)/"},
  {"id": "89", "weight": "0.20", "day": "/Date(1796083200000)/"}
]}}"""
rows = json.loads(answer)["d"]["results"]

print("float:  ", sum(float(x["weight"]) for x in rows) == 0.3)
exact = sum(Decimal(x["weight"]) for x in rows)
print("Decimal:", exact == Decimal("0.3"), exact)

millis = int(rows[0]["day"][6:-2])
print("day:    ", datetime.fromtimestamp(millis / 1000, UTC))
```

Converting with `float` throws the protection away. Use `Decimal`, as in [aula:dinheiro].

Version 4's answer of changes holds another surprise. A **changed** item has to bring only the properties that changed, and the rest may not come [@odatajson, section 15.2]. Whoever replaces the full record with that answer deletes good fields. So there are two opposite rules. After a *fetch of the item*, replace everything. After an *answer of changes*, update only what came, in the order in which it came.

## Ask for fewer fields and make fewer trips
A delivery may have a hundred fields, and the screen uses three. `$select` asks only for those. There is a measurement, in another technology, of how much that is worth. Gleison Brito, Thais Mombach and Marco Tulio Valente, of UFMG, in Brazil, migrated seven systems from REST APIs to GraphQL, in which the client chooses the fields. The returned document shrank by 94% in number of fields and 99% in bytes, at the median [@brito2019]. These are seven systems, with wide public APIs, and the gain comes from choosing fields, something OData also allows. Do not expect 99% from a narrow API.

In another study, 22 students wrote queries in both forms and took less time with GraphQL, medians of 6 and 9 minutes, with the advantage concentrated in queries with many parameters [@brito2020]. OData has long queries of that kind. The inference is ours: write them once, with a test, and not on every screen.

`$select` also has a privacy side. The delivery brings the name and address of the person receiving it. The picking screen does not need them. A field nobody asked for cannot leak.

# quebre
## The notice that leaves before the write
The third row of the program on orders is a real case of design, and not a curiosity. The notice may leave from inside a transaction that has not finished. It may also leave at the right time, while the query is served by a replica of the database that runs a few seconds behind. In both cases, the fetch arrives early and brings the old value.

DBLog sets this as a requirement on the source: the read has to see everything that was confirmed before it [@andreakis2020, p. 4]. You do not control that in SAP. You can measure it. Compare the change date that came in the fetch with the time of the notice. If the fetch brings a date *earlier* than the notice in some of the cases, there is a delay, and the proportion says how large. The usual patch is a second fetch, a minute or two later, only for those cases. It shrinks the failure, and the overnight check catches the rest. On the publishing side, the proper repair is the one in [aula:outbox].

## 404 has three meanings, and only one says delete
The 404 code says that the server did not find the resource, or does not want to say that it exists. The 410 code states the removal, and the standard itself leaves each server free never to use it [@rfc9110, section 15.5.11]. For the screen, a 404 may be:

1. the delivery was deleted;
2. the delivery exists, and **this user has lost permission** to see it;
3. the address was built wrongly.

A result filtered by permission does not prove absence, unless the interface says so in plain words [@andreakis2026b, p. 3]. The second cause is treacherous because it comes in blocks. Someone adjusts an access profile on Friday afternoon, 400 deliveries start answering 404, and the screen deletes them with perfect discipline.

A cheap safety catch separates the cases. Count the 404s per hour. One or two are deletions. Thirty in ten minutes are something else: stop deleting, mark them as "no answer" and call someone. The limit comes from your own history.

## The day you have to start again
If the service offers an address for changes, life improves. The last piece of the load brings an `@odata.deltaLink`, and a call to it returns what was created, changed and deleted since then. When the query has a filter, the standard even requires that an item which *no longer meets* the filter appears as removed [@odata401, section 11.3.1]. The answer may give the reason for the removal: `deleted`, if it was deleted, or `changed`, if it left the filter [@odatajson, section 15.3]. It is the distinction the 404 does not make.

But that address expires. The service keeps the history for a while and, after that, answers 410, with a pointer to fetch everything again [@odata401, section 11.3.2]. WebDAV, a standard for files on the web, has the same rule for its sync token [@rfc6578, section 3]. It is not bad luck. It is what happens to any history of limited size when someone takes too long to return.

Reloading looks innocent: run the load again over the top. The program shows three ways of doing it. The copy has four deliveries. Delivery 89 was deleted while nobody was looking. Delivery 91 was born during the reload, after its page had gone by, and entered the copy through a notice.

```python rodar
sap = {"88": 6, "90": 4, "91": 3}
copied = {"88": 5, "89": 2, "90": 4, "91": 3}
new_list = {"88": 6, "90": 4}

only_write = {**copied, **new_list}
swap_all = dict(new_list)

with_question, questions = {**copied, **new_list}, 0
for number in sorted(copied.keys() - new_list.keys()):
    questions += 1
    if number in sap:
        with_question[number] = sap[number]
    else:
        del with_question[number]

for name, final in [
    ("only writes what came", only_write),
    ("swaps the whole copy", swap_all),
    ("asks about the missing", with_question),
]:
    print(f"{name:24}", final, "right" if final == sap else "wrong")
print("questions:", questions)
```

Writing only what came leaves 89 as a **ghost**, because a load brings what exists and does not speak of what is missing. Swapping the whole copy kills 91, which is real. The third way asks, one by one, about those that were in the copy and did not come in the list. They are few questions, and each has a fresh answer. Andreakis reaches the same caution in the general case: the list serves to find *candidates*, and only a new query at the source authorises a removal [@andreakis2026b, p. 16].

## The ceiling that dropped on closing day
30 November, the last day of the month. At 13:00, Cássia's screen stops changing. She picks another 40 deliveries from what is written there. Nine leave with the wrong quantity.

Téo, who built the screen, finds the cause within an hour. The daily ceiling, agreed at 10,000 fetches, is at 3,000. At 10 notices a minute, 3,000 run out in 300 minutes: from 8:00 to 13:00, exactly as the sum says. The person who lowered it was Leda, who looks after SAP operations. She did not tell anyone.

"You brought picking down," says Téo. "Your screen brings my month-end down," Leda replies. She has a chart: from 14:00 to 18:00, when accounting closes the month, the system runs at its limit, and the screen is the largest consumer of calls. Last month, Ivone, from accounting, left at 23:00 and asked for something to be done. Leda did what was within her reach, and did not enjoy being the only one to decide.

Notice that all three are right about something, and that **the number 10,000 does not describe anyone's problem**. Leda's is the afternoon. Cássia's is the open deliveries. Ivone's is going home. A daily ceiling does not speak of the afternoon, or of an open delivery, or of Ivone.

Nair, from architecture, brings the sum for grouping notices to the table. Until 14:00, everything as usual: 360 minutes, 3,600 fetches. From 14:00 to 18:00, on closing days only, the screen waits 5 minutes before fetching: $2,400 \times 0.44 \approx 1,067$. The day adds up to 4,667 fetches. That is more than Leda's 3,000, and at the time that matters to her the load falls to less than half.

```svg alt="Chart of cumulative fetches from 8:00 to 18:00: with the cut, the line climbs to 3,000 at 13:00 and stops; with the agreement, it climbs to 3,600 at 14:00 and goes on more slowly to 4,667" legenda="Look at the slope, which is the load on SAP. The agreement eases the afternoon, which was the time of the problem, without switching the screen off."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="20" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">Fetches on closing day</text><path d="M40 40V220H370" fill="none" stroke="#4b5b6e" stroke-width="2"/><text x="40" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">8:00</text><text x="190" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">13</text><text x="246" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><text x="360" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">18:00</text><path d="M40 112.00000000000001H370" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="368" y="104.00000000000001" font-size="15" text-anchor="end" fill="#fb8b8b">ceiling 3,000</text><path d="M40 220.0L200 112.00000000000001H360" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M40 220.0L232 90.4L360 51.988" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="2 5" stroke-linecap="round"/><rect x="40" y="256" width="18" height="8" rx="3" fill="#6aaeff"/><text x="66" y="265" font-size="15" text-anchor="start" fill="#e6edf3">unannounced cut: stops at 13:00</text><rect x="40" y="280" width="18" height="8" rx="3" fill="#34d399"/><text x="66" y="289" font-size="15" text-anchor="start" fill="#e6edf3">agreement: slower from 14:00</text></svg>
```

The agreement asks something of each of them:

- **Cássia** works, four hours a month, with a screen up to 5 minutes behind. She asks for one thing in return: the time of the last fetch written next to the quantity. That way she knows when to check on the shelf.
- **Téo** spends two days building the wait, and loses the instant screen he was proud of.
- **Leda** accepts a total above the one she had set, and undertakes not to change the ceiling without telling the owners of the programs.
- **Ivone** joins the conversation each month. She was the one who raised the problem, and nobody had invited her.

There was a fourth proposal. A consultancy offered to replace the notices with events that carry the whole delivery, with no fetch at all. That is 12 days of work and an in-house event to maintain. It solves the ceiling and creates another owner. It was left for the day a second team wants the same event.

### What is known about sharing a resource
A system that several teams query resembles a well or a pasture: each one's use reduces what is left. Elinor Ostrom proposed eight principles for groups that look after this kind of resource well. Michael Cox, Gwen Arnold and Sergio Villamayor Tomás went to check them against 91 studies [@cox2010, p. 1 and 4].

The principle with the highest ratio between cases for and against is a detail of monitoring: **whoever measures answers to those who use**, or is one of them. Among 38 cases, 35 agree with it and 3 do not. Taking part in changing the rules, for those affected by them, also holds up, with less force: 36 cases for and 13 against [@cox2010, table 3, p. 8].

Read this with care before you quote it in a meeting. These are forests, fisheries and irrigation systems, and not APIs. The studies were chosen because they speak of the subject, and success and good rules appear together without proof of which caused which. The authors themselves record the criticism that the principles turn into a universal recipe [@cox2010, p. 13]. The bridge to SAP is ours. It suggests what to try: a chart of consumption per program that **all the owners see**, in place of one that only Leda sees.

**One step up.** A principal notices that the ceiling was negotiated once and became a password: nobody remembered the reason. She asks for every limit to come with its reason, an owner and the rule for changing it. Whoever directs the area looks at another scene. Leda was held to account for the slowness and was not given the authority to bring people together. When you ask someone to protect a system and do not say how to negotiate, they use the only key they have. The director who pressed Leda in October helped to lower that ceiling.

# agora
## From recognition to the exam panel
::: exercicio The list that ends early
A reader stops when a page comes with fewer items than the agreed size. The service returns pages of "up to 500" and sometimes sends 480 with the address of a next page. What happens, and how would you find out without reading the code?
:::
::: solucao
The reader stops at the page of 480 and ignores the rest. With no error. To find out, compare the count of the copy with the count at the source, requested with `$count=true`, at a quiet moment. The difference will be in the hundreds, and the missing items will have high numbers, because the cut always falls at the end. The repair is to use the only sign of the end the standard guarantees: the absence of the address of the next page.

**Marking, from 0 to 3.** Says there is no visible error (1). Proposes a check that does not depend on the reader (1). Names the right sign (1).
:::

::: exercicio The wait that fits the agreement
Picking accepts seeing the quantity up to 1 minute late. There are 25 notices a minute, coming from 50 deliveries, over a 10-hour day. The ceiling is 10,000 fetches, and the check uses 12. Does grouping notices with a 1-minute wait fit? What wait would fit?
:::
::: solucao
There are $25 \times 600 = 15,000$ notices a day. Each delivery sends one on average every $m = 50/25 = 2$ minutes. With $w = 1$, the share left is $1/(1 + 1/2) = 0.67$, or 10,000 fetches. With the 12 for the check, 10,012: **it does not fit**, and by very little.

To fit within 9,988, you need $1/(1+w/2) \le 9,988/15,000$, which gives $w \ge 1.004$ minutes. It breaks the agreement by a quarter of a second.

The mature answer is not to use 1.004. A plan with no slack breaks on the first busy day. Bring the options: accept 90 seconds, with $15,000/1.75 \approx 8,571$ fetches; wait only for deliveries not yet started; or ask for a higher ceiling, with this sum in hand.

**Marking, from 0 to 4.** Correct sum (1). Notices that slack is missing, and not only that it is over by 12 (1). Brings at least two ways out (1). Says who decides about the delay, which is picking (1).
:::

::: exercicio Find the condition that fell
A colleague solved the slow queue with four readers in parallel. Days later, one in every few hundred deliveries keeps an old value until the next day. Listening starts before the load, and all the notices arrive. Which condition of the theorem fell? Give two repairs and say which one does not depend on SAP.
:::
::: solucao
The third fell: one request at a time, per item. Two readers handle notices for the same delivery, and the older read is written last. The symptom "back to normal the next day" fits the overnight check correcting what nobody corrected during the day.

Sending every notice for the same delivery to the same reader does not depend on SAP. Comparing versions does: it needs a field that grows with each change. The ETag will not do, because it does not say which is newer.

**Marking, from 0 to 4.** Names the condition (1). Explains by the order of the writes, and not by "slowness" (1). Two repairs (1). Separates what depends on the source (1).
:::

## Qualifying question
::: exercicio The supplier says notices are enough
A co-operative is going to copy 6,000 deliveries a day. The supplier of the queue writes: "our delivery is guaranteed, at least once; the initial load and the daily check are unnecessary after the first week". The SAP team says that queries are served by a replica with a delay of up to 8 seconds, and that the permission of the integration user is reviewed every quarter.

Assess the sentence. Say what it guarantees, what it does not, and which one-day experiment would show the difference.
:::
::: solucao
**What the sentence guarantees.** That a *published* notice arrives. That is one part of condition 2.

**What it does not guarantee.** That every change publishes a notice: a bulk load or an old program may write without going through the path that publishes. That the fetch sees the change: with a replica up to 8 seconds behind and a fetch within 1 or 2, some reads come back old. And that a 404 means a deletion: in the quarterly review, the permission may shrink, and the copy with it.

**Why the check stays.** All three failures are silent on the side of the copy. No program that only listens to notices can perceive the notice that never existed. You have to look at the source by another path.

**The experiment.** For one day, record the time of each notice, the change date brought by the fetch and the result of the overnight comparison, item by item. (a) Count the fetches with a date earlier than the notice: they measure the delay of the replica. (b) Take the night's differences and look for the notice of each: those without one measure the silent changes. (c) In a test environment, remove the permission for ten deliveries and see whether the screen deletes them.

**What is decided.** A delay of 15 seconds before the fetch, which covers the 8 with slack; the daily check kept; the safety catch on 404. You accept reviewing the check down to weekly if, over three months, (b) gives zero. "Never again" is not accepted, because a new program can change (b) without warning.

**Marking, from 0 to 10.** Separates delivery of the notice from existence of the notice (2). Uses the 8 seconds in the sum for the fetch (2). Links the review of permission to the 404 (2). An experiment that measures, with data the supplier does not control (2). A decision with a condition for review, without accusing the supplier of lying (2). It is also valid to argue for a weekly check from the start, if the cost of a day of error is low and that is stated in numbers.
:::

## A research plan that fits in one semester
**Question.** In integrations with an ERP, what share of the differences between source and copy comes from a change with no notice, from a read made too early and from writes out of order?

**Method.** Three integrations in production, over eight weeks. Every difference found by the overnight comparison is classified using the history of notices, the change date read and the order of writing. Two people classify a sample of one hundred separately, and their agreement is published.

**Data.** Only keys, times and versions. No business field, no name.

**Threat to validity.** Differences that are born and healed on the same day escape the overnight comparison. A sample of items compared every hour, in one of the weeks, estimates how many. And three integrations do not represent the whole: the result describes cases, and not the market.

# lembrar
## What is firm, what is documentation and what is ours
**Proved, within the conditions.** The convergence of the load with notices, in this design, has the proof written above and a test of every order of a small case. The test is not a proof of the general case. The broad result, for replicas fed by a change log, is by Andreakis, checked by computer [@andreakis2026a].

**Written in a standard.** The end of the list, the opaque address, the 410 for an expired address, what identifies an event.

**Written by SAP, read on 30 December 2026.** The adapter's page size field, the example of fetching by timestamp, the limits of the queue. Product pages change without warning: read them again before you design.

**Ours.** The sum for grouping notices, the message sizes, the safety catch on 404, the scene of the ceiling and the bridge between natural resources and API calls.

**How far we read.** Of the 20 works in this lesson, 3 were read only in the abstract or the opening. The three works by Andreakis are texts without peer review, two of them from this year; we read the parts cited. We did not find, in this search, an independent study measuring copy failures in OData integrations with SAP, nor a thesis on it in the repositories we consulted.

## Where specialists still disagree
::: debate A small notice or a notice with data?
On one side, the small notice keeps the data in a single place, does not grow old in the queue and respects permission at the time of reading. On the other, the notice with data spends no ceiling, does not suffer from a replica that lags and stays useful while SAP is down. SAP publishes both types and asks, in its study material, why someone would prefer the first [@sapeventos]. Our reading: the answer depends on which resource is scarce. If it is the calls, carry data. If it is the space in the queue or confidentiality, notify and fetch.
:::

::: aberto How much can be guaranteed with queries alone
Andreakis's most recent work treats the case with no reliable notice and no change log. It shows that choosing the next read from the values already seen can keep more items fresh than a fixed order, with the same number of queries, and that a limit on queries per second does not, on its own, guarantee a deadline [@andreakis2026b, p. 1 and 47]. What remains to be seen is how much of that survives a real ERP, in which the ceiling changes at the end of the month and changes come in bursts. One way to investigate is to replay, over a month's history of notices, the two reading policies and compare the delay of the open deliveries.
:::

## What to take to the next design review
1. Does listening start before the first page? Who makes sure of that after a reinstallation?
2. Is the next page a position or a key? Was it tested by deleting an item?
3. Does the notice leave before or after the write? Does the query go through a replica?
4. What does the program do with thirty 404 answers in ten minutes?
5. Can two readers handle the same delivery at the same time?
6. How soon does the address for changes expire, and what happens to deleted items on the reload?
7. Does the ceiling have an owner, a reason and a rule for change? Can those who use it see the consumption?
8. Does the indicator measure the whole list or the items somebody is using?

**What would change our advice.** If the overnight comparison goes a year without finding anything, it can become rarer. If the service offers an address for changes with deletions and a validity of weeks, it replaces a good part of the notices, and listening stays only for those who need seconds. And if the screen can wait an hour, forget the notices: 120 pages a day will do, with one part fewer to wake someone in the night.
