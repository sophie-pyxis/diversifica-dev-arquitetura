# ideia
## "One order per sale" is two promises, and each one fails in its own way
The sentence looks like a single promise. Separate its two halves and the whole project changes shape.

::: definicao The two halves, in this lesson
**At most one.** At no moment does the ERP hold two orders for the same sale. A violation is a fact: you can point to the day, the time and the two numbers.

**At least one, by a deadline.** Every closed sale gets an order within an agreed time. A violation is an absence: it exists only because somebody knew the order should be there.
:::

The first half is protected **at the door**, at the moment of saving. The second has no door. No program on the ERP side can refuse a notice that never arrived. It needs somebody who watches the clock and the list on the other side.

That is why the nursery's solution has two pieces, and not one piece plus a spare. The unique reference deals with what came too often. The check deals with what did not come. Removing the second "because the first already works" is a common cut at the end of a budget, and the "Watch it run" part shows what it costs.

Notice who suffers from each failure. A doubled order shows up quickly: Nilton picks the trees twice, and the lorry comes back full. A missing order is silent. The person who finds out is the customer, on the delivery date.

## The case the manuals describe is this very one
There is nothing exotic about the nursery's situation. Salesforce's guide to integration patterns opens one of its chapters with it: the opportunity closes in the CRM, the CRM does not process orders, and the order has to be born in another system, without the CRM waiting [@sfpatterns2026, p. 16]. The pattern is called "fire and forget".

The name misleads. Whoever fires may forget. The **company** may not. In the same chapter, the document says what is left for somebody to remember: with one of the options on offer, the automatic retries stop after 24 hours, and whatever failed goes to a list that an administrator has to watch [@sfpatterns2026, p. 21]. What the program forgets becomes a person's work. If nobody says who that person is, the work does not vanish; the person does.

On the ERP side, the worry is the other half. SAP's documentation for an adapter that delivers documents gives a warning: if nobody defines the message identifier, the adapter creates a new one, and a message already delivered may be processed again when somebody repeats the sending [@sapidoc2026]. Read the two pages together and the seam appears. One supplier says "I may send it more than once". The other says "I only recognise the repeat if you keep the name". The contract that joins the two sentences is in neither manual. It is yours.

## The sale does not turn into an order: it authorises one
We say "the sale becomes an order", as if one document changed into the other. [aula:erpcrm] showed that they state different things: one says there was an agreement, the other tells the company to start work. Between the two there is a decision, and the integration takes it alone, dozens of times an hour.

What decision? That **work can start now**. When orders were typed by hand, somebody's eyes passed over them: does the address exist? Is it the same customer? Will it fit in the lorry? When the typing goes, those questions are not answered. They stop being asked, unless someone writes them into the contract.

| What the sale knows | What the order needs | Who fills the gap |
|---|---|---|
| customer in the CRM, `C1` | customer in the ERP, `000001` | the table of pairs, from [aula:mestreerp] |
| agreed amount | items, quantities, price of each | the CRM, if it sells by item |
| "deliver next week" | date, address, who receives | sales |
| nothing about tax | tax treatment and taxes | the ERP, with the tax department |
| nothing about the customer's ground | whether delivery is possible that day | today, nobody |

The last row looks like a detail of plant nurseries. It is the centre of the scene in "Your turn".

## A quick tour of the lessons that hold this one up
This case puts together pieces you have already studied. It uses their results and does not repeat them.

- Why saving in two systems and notifying afterwards always leaves a gap: [aula:duplaescrita].
- How to keep the notice together with the saved record: [aula:outbox].
- What a check can see and what no check can see: [aula:reconciliar].
- Who is in charge of each customer field: [aula:mestreerp].
- What happens after the order, from shipment to money: [aula:pontaponta].
- How each product receives the call: [aula:sapidoc], [aula:protheusrest], [aula:sfcdc].
- What connecting an outside system may cost in licences: [aula:licencaindireta].

What is left for this lesson is the **assembly**: what guarantee comes out of the pieces together, under which conditions it stops holding, who deals with the remainder, and what the company loses when the typing disappears.

# imagine
## The numbered nail is right about refusing and hides the cutting
**Where the image is right.** Ramiro does not ask whether the slip is the first or the second. He looks at the nail. The answer depends on what already exists, and not on the memory of whoever sent it.

**Where it misleads.** In the workshop, hanging the slip and seeing that the nail is taken are one gesture. In a program, looking and saving are two moments. If two tailors look at the same empty nail, both cut the cloth. The "Line by line" part counts in how many orders of events that happens.

**What it hides.** First, nails run out. If somebody clears the wall at the end of the year, last year's job 1 will be accepted again. Second, Dalva reads her book aloud **every day**, and the story does not say what happens when she goes on holiday. Third, Ramiro sometimes shouted up the stairs: "that collar does not go with this cloth!". A basket that goes down on its own takes the slip and does not bring the shout back.

# preveja
## "All you have to do is try again"
Trying again is the right reaction to a network failure, and also where doubled orders come from. Ganesan Ramalingam and Kapil Vaswani start from that tension. The natural path when something fails is to repeat, and repeating works only when the operation can stand it. Their work handles together two things that tend to be studied apart, the crash of a process and the duplicated message [@ramalingam2013].

The mistaken prediction is not in repeating. It is in believing that **silence** means "it did not happen". Silence has two possible pasts: the ERP never received the call, or it received it, saved it, and the reply was lost on the way back. From the sender's side, the two look the same.

## "A direct call is simpler than a notice"
Simpler to draw, yes. The option the architecture turned down, the CRM calling the ERP on the spot, has a single arrow. Count the situations in which Cecília is left with no answer: the ERP down, the ERP slow, the network between them, the reply lost. In all of them she watches a spinning screen after the customer has said yes. What does she do? She clicks again.

A direct call does not remove repetition. It changes its author: instead of a program that repeats with the same reference, a person who repeats in a hurry. If the screen creates a new reference at each click, the door recognises nobody.

## "If the total matches, everything is there"
The CRM closed 400 sales, and the ERP has 400 orders. One sale is missing, and another went in twice. The total is the same.

[aula:reconciliar] proves that no sum closes that blind spot. A recent study shows the same mistake in another kind of worker. Boao Dong put six configurations of artificial intelligence agents in front of an operation that had failed without saying whether it had taken place, in 6,840 simulated runs. When the system allowed a look-up of **the record**, the agents almost never duplicated: in 0 to 7% of the failure cases. When the look-up returned only a count or a balance, some sent again and others stopped. One configuration reached 70% unsafe repeats [@dong2026, p. 1]. And of the 442 runs that duplicated while seeing only the total, 422 ended with a report of success [@dong2026, p. 2].

It is a laboratory test, with invented tasks, by a single author and not yet peer reviewed. The lesson fits the nursery's and serves people and machines alike: offer the question "**is there an order for this sale?**", and not "how many orders are there?".

::: exemplo Before you go on, place a bet
The nursery connects everything as the lesson designed it. Six weeks later, no sale has been lost and none has been repeated. Even so, a town council loses 140 young trees in one morning, and the link is the cause. Write in one sentence what you think happened. The answer is in "Your turn".
:::

# rodar
## The 27 histories of a notice, told one by one
Instead of arguing about whether the key "should be enough", you can list everything that may happen. Suppose up to three attempts. Each has one of three fates: it is lost on the way; the ERP saves and the reply is lost; the ERP saves and the reply arrives. That makes $3^3 = 27$ histories. The program runs all of them through four designs.

```python rodar
from itertools import product


# fate of each attempt:
# L = lost on the way
# S = the ERP saved it, and the reply was lost
# A = the ERP saved it, and the reply arrived
def attempts(history, repeats):
    made = []
    for fate in history:
        made.append(fate)
        if fate == "A" or not repeats:
            break
    return made


def orders(history, repeats, key, checks):
    saved = sum(f in "SA" for f in attempts(history, repeats))
    if key:
        saved = min(saved, 1)
    if checks and saved == 0:
        saved = 1
    return saved


designs = {
    "notify only": (False, False, False),
    "notify and repeat": (True, False, False),
    "repeat with a key": (True, True, False),
    "key and check": (True, True, True),
}
print("design                 none  one  several")
for name, options in designs.items():
    count = [0, 0, 0]
    for history in product("LSA", repeat=3):
        count[min(orders(history, *options), 2)] += 1
    print(f"{name:20}", *(f"{n:6}" for n in count))
```

Read one row at a time.

**Notify only** loses the sale in 9 of the 27 histories. It is the design of someone who trusts the network.

**Notify and repeat** loses almost nothing, and creates doubled orders in 10. The team that "solved" the losses with a retry loop swapped a silent defect for a noisy one.

**Repeat with a key** ends the doubles. **One** history with zero orders remains: the one with three lost attempts. It is one row in 27 in the table, and not a chance of 1 in 27. The histories are not equally likely. When the ERP spends the afternoon down, that row stops being rare and becomes the only one.

**Key and check** ends with one order in every history. The program supposes that the check runs, sees the sale and manages to save. Each of the three suppositions has a name and a time limit, and the "Line by line" part deals with them.

## The 14:59 sale is not ready at 15:00
The nursery's constraint is an ERP that is down for an hour a day. Suppose the outage runs from 2 pm to 3 pm. There are 40 sales an hour, and the link can create 120 orders an hour while the ERP is up. The numbers are still invented. At what time does each sale become an order?

```python rodar
ARRIVE = 40 / 60  # sales a minute
LEAVE = 120 / 60  # orders the link creates a minute
OUTAGE = 60  # minutes, from 2 pm to 3 pm


def clock(minutes):
    total = 14 * 60 + round(minutes)
    return f"{total // 60}:{total % 60:02}"


def ready(sale):
    ahead = sale * ARRIVE
    return max(sale, OUTAGE + ahead / LEAVE)


for sale in (0, 30, 59, 70, 80, 95):
    end = ready(sale)
    print(f"closed {clock(sale)}  order {clock(end)}  wait {end - sale:3.0f} min")
clears = OUTAGE * LEAVE / (LEAVE - ARRIVE)
print("the queue clears at", clock(clears))
```

```svg alt="Chart: the queue climbs from 0 to 40 sales between 14:00 and 15:00, with the ERP down, and falls to zero at 15:30; a green line at 15:20 marks when to close the picking list" legenda="Move from left to right. The climb is the outage; the fall is the spare capacity. The green line is the first moment at which every sale up to 15:00 has an order."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 40V200H384" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="50" y="48" width="186.0" height="152" fill="#3f2529" opacity=".55"/><text x="143.0" y="66" font-size="15" text-anchor="middle" fill="#fb8b8b">ERP down</text><path d="M50.0 200.0L236.0 56.0L329.0 200.0H384" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50.0 200.0L236.0 56.0L329.0 200.0"/></circle><path d="M298.0 88V200" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><text x="316.6" y="82" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">close the list</text><text x="50.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">14:00</text><text x="236.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">15:00</text><text x="329.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">15:30</text><text x="22" y="61" font-size="15" text-anchor="start" fill="#a9b7c6">40</text><text x="26" y="204" font-size="15" text-anchor="start" fill="#a9b7c6">0</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#6aaeff">sales waiting for an order</text></svg>
```

The 14:59 sale gets its order at 15:20. The queue clears only at 15:30, and during that half hour even those who closed after the outage have to wait. The promise "closed by 3 pm, leaves on the afternoon lorry" depends on a sentence that was not in the project: **Nilton can close the picking list only after 15:20**. If he closes it at 15:00, as he always has, 40 sales wait until the next day. The program is right, the ERP is right, and the promise is broken.

The general sum fits on one line. If the outage lasts $D$, sales arrive at a rate $\lambda$ and the link clears them at a rate $\mu$, larger than $\lambda$, the queue ends

$$ \frac{D\,\lambda}{\mu - \lambda} $$

after the ERP comes back. With 40 and 120, that is half the outage. If the link could clear only 60 an hour, it would be two hours. **Spare capacity is what buys the afternoon back**, and hardly anyone asks for it, because on good days it looks like waste.

Take care with the other side too. Clearing faster also pushes more work at the ERP in the very minute it comes back. Agree the pace with whoever looks after it. [aula:cascata] shows what a hurried return may cause.

## Three minutes of patience, and how many false alarms they avoid
The check looks at both ends at one moment. A sale closed twenty seconds ago is still on its way, and will look missing. How many are there? The law in [aula:little] answers: on average, the rate of arrival times the time to cross. With 40 sales an hour and 3 minutes to cross, there are $40 \times 3/60 = 2$ sales on the way at any moment. With no grace period, every check reports about two missing sales that are not missing. That is 20 a day, over 10 rounds.

Twenty false alarms a day teach a person not to look. So the grace period has to be longer than a **bad** crossing, and not longer than the average one. Here, 15 minutes cover an ordinary day. On the day of the outage they do not, and the right answer is not to raise the grace period to 90 minutes every day. It is for the check to know that the ERP was down, and to say so.

The query makes that distinction. Minutes are counted from the start of the shift; `erp_until` is how far the reading of the ERP can be trusted.

```sql rodar
create table sales(sale text, amount int, minute int);
insert into sales values ('V1', 900, 10), ('V2', 400, 95),
  ('V3', 700, 20), ('V4', 250, 118), ('V5', 300, 101);
create table orders(sale text, amount int);
insert into orders values ('V1', 900), ('V2', 450),
  ('V8', 120);
create table reading(now_at int, grace int, erp_until int);
insert into reading values (120, 15, 100);

select coalesce(s.sale, o.sale) as sale, case
    when s.sale is null then 'order with no sale'
    when o.sale is not null and o.amount = s.amount then 'right'
    when o.sale is not null then 'different amount'
    when s.minute > now_at - grace then 'on its way'
    when s.minute > erp_until then 'could not check'
    else 'missing' end as answer
from sales s full join orders o on o.sale = s.sale
cross join reading order by 1;
```

There are six answers, and not two. V4 closed two minutes ago: it is on its way. V5 is past the grace period, but closed after the last moment at which the ERP was read. To call V5 missing would accuse the sale of a fault in the reading. Only V3 is truly missing.

The last text of the first pass on what breaks asked for this difference between "nothing is missing" and "I could not check". The `erp_until` column is what makes it possible to honour the request. Without it, the check that read nothing and the one that read everything return the same screen.

# linhas
## What exactly is guaranteed, and under which conditions
The first pass says: the key prevents repeats and the check finds what is missing. It can be said in a way that somebody could knock down. That is what makes the sentence useful in an architecture review.

::: teorema One order, and one only
Suppose four conditions:
1. **One door.** Every order that comes from a sale is born through an operation that verifies the reference and saves in a single step, and the reference is never forgotten.
2. **One name.** Each sale has one reference, always the same, and two sales never share one.
3. **One gaze.** Every closed sale stays visible to the check until it has an order.
4. **One return.** The check runs again and again, and for each missing sale there comes a moment when the door answers "created" or "already there".

Then, at every moment, each sale has at most one order; and every closed sale ends up with exactly one. This holds for any number of notices that are repeated, lost or out of order.
:::
::: demonstracao
**At most one.** Suppose two orders for sale $v$. By condition 1, both went through the door, one after the other, because each passage is a single step. By condition 2, they carried the same reference. When the second arrived, the reference of the first was already saved and had not been forgotten. The door would have answered "already there", without saving. Contradiction.

**At least one.** Suppose $v$ was closed and never gets an order. By condition 3, it appears as missing in every round of the check. By condition 4, in some round the door answers "created", and then there is an order, or "already there", and then there already was one. Contradiction.

Together the two halves give exactly one. No step used the number or the order of the notices.
:::

Notice what the proof did **not** use: the notice. The whole link stays correct if no notice ever arrives. The notice only buys speed. That is the question to ask of any integration proposal: *if the fast path disappears for a day, what is still true?*

The conditions are where the project really breaks. One at a time.

## Condition 1: the reference somebody archived
"Never forgotten" sounds excessive. Look at the ERP three years from now. To keep the screens fast, somebody moves old orders to another table. The rule against repeats covers the live table. If a check reprocesses old sales, by mistake or in a migration, the door recognises none of them and creates them all again.

The defence is to separate two lifetimes. The **order** may be archived. The **reference** stays, in a small table with the sale code, the order number and the date. It takes a few bytes per sale. With 400 sales a day, 250 days a year, that is 100,000 rows a year.

And "a single step"? The program puts two copies of the link, A and B, in front of the same sale, V7. Each one asks and then saves. There are six possible orders of events.

```python rodar
from itertools import permutations


def run(order, unique_key):
    erp, saw, created = [], {}, 0
    for copy in order:
        if copy not in saw:
            saw[copy] = "V7" in erp
        elif not saw[copy]:
            if unique_key and "V7" in erp:
                continue
            erp.append("V7")
            created += 1
    return created


orders = sorted(set(permutations("AABB")))
for order in orders:
    print(" ".join(order), "| only asks:", run(order, False), "| unique key:", run(order, True))
```

Whoever only asks before saving creates a doubled order in four of the six. The two that escape are those in which one copy finishes before the other begins. That is what happens in testing, with one person clicking. So the defect passes acceptance and appears on the first busy afternoon.

With the unique key, it is the database that refuses, at the moment of saving. If your product does not offer that rule on a field you can use, the sentence "we check first" is no substitute. Ask the supplier for the name of the field and for the behaviour with two simultaneous orders, in writing. The public order contract from TOTVS, for instance, has room for the customer's order number [@totvsorder]. The contract page does not say that this field refuses repeats. That is the question still to be asked.

## Condition 2: whoever gives the name decides what "the same thing" is
There are four candidates for the reference, and each defines "repeated" in its own way.

| Reference | Recognises | Lets through | Blocks for no reason |
|---|---|---|---|
| number of the **notice** | the same notice sent again | two notices of the same sale | nothing |
| code of the **sale** | any notice of the same sale | nothing, as long as a sale makes only one order | the second legitimate order of the same sale |
| **content**: customer, items, amount | an identical repeat | a repeat with one comma changed | two equal purchases on the same day |
| a number created **at each attempt** | nothing | everything | nothing |

The last row looks absurd and happens a lot. It is what the SAP adapter does by default when nobody defines the identifier [@sapidoc2026]. It is also what most of the models did in Dong's test: three out of five mostly added the key **on the second attempt**, when it can no longer recognise the first [@dong2026, p. 1]. The key has to be born with the sale, before the first call.

The third row has been measured too. Artem Trofimov and Boris Novikov examined recovery attempts by agents that had done part of the work and then failed. If the system had recognised repeats by the content of the call, it would have caught every harmful write in 14 to 18 of the 30 harmful cases, and blocked **necessary** writes in another 30 episodes [@trofimov2026, p. 4]. Two councils may buy 50 trees for 1,500 on the same day. The same council may buy twice.

The sale code is the nursery's best choice, and it carries a hidden decision: *one sale makes one order*. On the day a council closes a sale for three squares, with three deliveries, the correct key will refuse the second order. The repair is to name what repeats, with the key **sale plus delivery**: `V9-1`, `V9-2`, `V9-3`. Decide this before the first large sale. Changing the rule for the key later means rewriting the reference on orders that already exist.

## Condition 3: is seven days a lot or a little?
The nursery's architecture compares the sales of the last 7 days, every hour. The figure looks like a comfortable guess. The minimum can be worked out.

::: teorema The size of the window
Let $f$ be the grace period before a sale is called missing, and $S$ the longest time between two consecutive checks that **ended well**. If the window reaches at least $f + S$, every sale the notice lost is found. If it is smaller, there is a sale that escapes.
:::
::: demonstracao
The sale closes at moment $t$ and can be reported only from $t + f$ onwards. The next check that ends well comes at most $S$ after that. At that moment the sale is at most $f + S$ old. If the window reaches that age, the sale is inside it.

For the second sentence, choose the worst case: the sale becomes reportable right **after** a good check, and the next good one takes the whole of $S$. The sale will be almost $f + S$ old. A smaller window has already left it behind, and no future check looks at it again.
:::

With a grace period of 15 minutes, 7 days can stand an $S$ of up to 6 days, 23 hours and 45 minutes. A long public holiday fits. An access account locked on the eve of Tadeu's holidays does not. Notice that $S$ is not the interval on the timetable. "Every hour" is the plan; $S$ is what happened in the worst month of the year.

```svg alt="Three bars starting when the sale closes: retries for 24 hours, event kept for 72 hours and a 7-day window for the check; only the last one goes past the band of a 4-day holiday" legenda="Each bar is how long one piece still remembers the sale. Only the one that goes past the yellow band is any use after the holiday. The first two limits come from a supplier’s guide, read on 30 December 2026."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="28" y="30" width="196.79999999999998" height="206" fill="#3a3214" opacity=".6"/><text x="134.39999999999998" y="50" font-size="15" text-anchor="middle" fill="#facc15">4-day holiday, nobody in</text><text x="36" y="76" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">retries</text><rect x="28" y="84" width="49.199999999999996" height="20" rx="4" fill="#6aaeff"/><text x="85.19999999999999" y="99" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">24 hours</text><text x="36" y="132" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">event kept</text><rect x="28" y="140" width="147.6" height="20" rx="4" fill="#c084fc"/><text x="183.6" y="155" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">72 hours</text><text x="36" y="188" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">window of the check</text><rect x="28" y="196" width="344.4" height="20" rx="4" fill="#34d399"/><text x="364.4" y="211" font-size="15" text-anchor="end" fill="#0f1419" font-weight="700">7 days</text><text x="36" y="258" font-size="15" text-anchor="start" fill="#a9b7c6">the sale closes here</text><path d="M28 34V244" stroke="#e6edf3" stroke-width="2"/></svg>
```

Compare it with the time limits on the other side, which are not yours. In Salesforce's guide, one of the options repeats for 24 hours; another keeps the event for 72 hours, for anyone who wants to fetch it again [@sfpatterns2026, p. 21]. These are figures from version 68, read on 30 December 2026; confirm the ones in your contract. A long weekend goes past 72 hours. Whoever trusts only the replay loses Monday. The window of the check has to be **longer** than the memory of the means of transport, because it exists for when that memory runs out.

There is a stronger way out than a large window: replace "the last 7 days" with "every closed sale that still has no order number". The sale leaves the list only when the number comes back from the ERP and is saved on it. That list has no age limit. The guide itself suggests this return path, in which the CRM keeps the identifier of the record created on the other side [@sfpatterns2026, p. 18]. The price is one more write, which can also get lost. So keep both: the list with no age limit to find, and the reading of the ERP to confirm.

## Condition 4: a door that answers "no" for ever
"There comes a moment when the door answers created." For V3, from the customer with no pair, that moment does not come until Odete links the record. The link may insist every hour for a month. Worse: the insistence joins the same queue as the good sales.

Separate the answers by **who can change them**.

| Answer | What changes the answer | Who acts | How long before it goes up |
|---|---|---|---|
| down | time | the program, waiting longer each time | 1 hour, to Tadeu |
| customer with no pair | somebody in customer records | Odete | 1 working day; 1 hour if a delivery is booked |
| item that does not exist in the ERP | somebody in products | Nilton | 1 working day |
| different amount | the owner of the field | whoever approved the change | before the invoice |
| order with no sale | an investigation | Tadeu, with sales | 2 working days |

The sales that wait for people step out of the way of the others and get their own list. The technical name and the precautions are in [aula:dlq]. What this table adds is the last column. A list with no deadline is an archive.

## The contract as seen by whoever receives
The drawing of the contract, in the first pass, had four answers. The fifth is missing, and it does the most damage: **none**. Time ran out and nobody knows. The rule fits in three lines:

1. Silence is not "no". Repeat with the **same** reference.
2. "Already there" is success, and should bring the order number, for the CRM to keep.
3. "Already there **with another amount**" is not success. Return both amounts and stop.

The third line is usually missing. Suppose Cecília corrects the sale from 400 to 450 and closes it again. The new notice carries the old reference. If the door answers only "already there", the link marks it as done, and the order stays at 400 for ever. The comparison of amounts catches this later. The door could have said it at once.

# quebre
## A 208 million loss in one quarter, with a change of order system in the middle
In August 2004, Hewlett-Packard published its preliminary result for the quarter. The business that sold servers and storage to companies made an operating loss of 208 million dollars, against 20 million a year earlier. The company gave three causes. The first was the move, in the United States, to a new system for order processing and the supply chain, "more disruptive than planned". The other two were problems with sales channels in Europe and weak storage sales [@hp2004].

What does this case allow us to say? That a company with plenty of resources lost its step between ordering and delivering when it changed the piece in the middle, and told its investors so. What it does **not** allow is sharing the 208 million out among the three causes, or blaming a particular connection. The statement does neither, and whoever wrote it had an interest in explaining the quarter.

Twenty years later, Lamb Weston, which makes frozen potato products, told a story with more detail. When it moved its central systems in North America to a new ERP, it lost sight of part of the stock in its distribution centres. Sales for the quarter fell by 135 million dollars because of deliveries not made. Of a 16% fall in volume, the company put about 8 points down to orders it could not fill [@garland2024].

Two details in that report teach more than the total. **Mixed** orders, with several products, suffered more than those with a single product, and they belonged to the most profitable customers. And the finance director explained the difference for the next stage: in the factories, one can be switched on at a time and its effect isolated; with the central systems, that was not possible [@garland2024]. For the nursery, these become two rules. Test the link with the most complicated order of last month, and not with the most common one. And first switch on a part that can fail on its own.

## Four ways to have the key and still be wrong
**The key is right, and the sale was reopened.** Cecília reopens V1 to correct the address and closes it again. Same reference, and the door answers "already there". The new address does not arrive. The contract in the first pass warned that it only creates. The breakage happens because the CRM **screen** still allows reopening. A rule that lives only in the integration document does not hold back a button.

**The check repairs on its own what it should not.** For V2, the ERP has 450 and the CRM has 400. Somebody "improves" the check so that it makes the two equal. The next night, it wipes out a tree that the customer asked for by phone and Nilton added with authorisation. [aula:bidirecional] explains why no rule gets it right by looking only at the values.

**The dashboard measures what the link does, and not what the company promises.** "99.9% of notices delivered" means that, at 400 sales a day, one notice is lost every two or three days. Measure the promise: the share of sales closed by 3 pm that had an order before the picking list closed.

**Two companies, the same V1.** The online shop starts to send orders and also numbers its sales from 1. The shop's first purchase meets Cecília's V1 and hears "already there". Nobody sees an error. The shop's customer pays and receives nothing. The name needs a surname, with the origin in front: `CRM-V1`, `SHOP-V1`.

::: limite When this design is too big
If the nursery closed 8 sales a day, the typing would take half an hour. One person with a printed list of the day's sales and a pencil would do the check better than the program, because they would also ask the questions in the table in "The idea". A £70,000 link to save half an hour a day takes years to pay for itself. The sign that the time has come is not volume on its own. It is the first forgotten sale that nobody can explain.
:::

## The missing sale that is worth it, and the one that is not
How much money does the check protect? Suppose one notice in every 500 is lost, an average sale is worth 500 and the nursery works 22 days a month. That is $400 \times 22 / 500 = 17.6$ lost sales a month, or 8,800 in sales. The margin is smaller. At 30%, it is 2,640 a month, against the 2,000 that the whole link costs.

The sum is tight on purpose. It leaves out the customer who does not come back, and nobody has that figure. It also leaves out the link's real gain, which is the 27 hours of typing. Anyone who defends the check only by the money in the lost sale may lose the argument to an honest number. Defend it by what it lets you say: "all of yesterday's sales have orders, and I know, because I checked".

## What research on CRM and ERP does not answer
Anyone looking for proof that connecting the two systems brings profit finds little. Kevin Hendricks and colleagues compared announcements of implementations with company performance and found some improvement in profitability with ERP, and no sign of improvement with CRM [@hendricks2006]. The study looks at each system, and not at the connection between them. In Brazil, Ricardo Said's master's dissertation studied a steelmaker and concluded that having a solid ERP **beforehand** is what weighs most when connecting online sales [@said2007]. It is one case, and we read both works in abstract.

The order Said defends has a logic of its own. A fast link between a well-kept CRM and an ERP with poor customer records carries the problems sooner to the place where they cost more.

# agora
## Forty seconds from yes to lorry, and 140 trees on the pavement
The nursery's link has been running for six weeks. Aurélio, the director, showed the result at the general meeting: between Cecília closing and the order being born, the time fell from **two days to forty seconds**. There was applause.

On Tuesday, Cecília closes V2210: 900 young trees for the council of Lajeado Fundo, £27,000. The order is born in forty seconds. Nilton finds the list ready, picks the trees, and the lorry leaves early on Wednesday. At 11 am, the council's engineer calls. The holes along the avenue have not been dug yet. The digger comes on Monday. The trees stood on the pavement, on a day of 36 degrees. 140 died, or £4,200 in trees.

By 2 pm, the conversation in the corridor already has two sides.

- Cecília: "My sale was right. The system sent it too soon."
- Tadeu: "The link did what was written. Sale closed, order created."
- Nilton says nothing. Later, alone with you, he tells you something nobody had asked. Before, when an order went over a hundred trees, he used to call the customer: *"are the holes dug?"*. If they were not, he left the paper in the top drawer. "That was what people called the stockroom delay."

Go back to the document that approved the project. The reason was there: "the stockroom takes up to two days to start an order". The figure was true. Nobody asked what happened inside the two days.

**Hear each of them calmly.** Cecília is measured by closed sales, and closing early was what had been agreed. Nilton answers for trees lost, saw his phone call become a "delay" on a slide and concluded that complaining would look like defending his job. Tadeu delivered a £70,000 project on time, and the first public failure lands on his name. Aurélio told that story to people he respects. None of them hid anything. The phone call was in no system, and so it did not reach the survey.

Research knows this drawer. Robert Davison and colleagues interviewed 31 people in a multinational with an imposed system that did not fit the local work. The workarounds they invented and coordinated among themselves went against company policy, and allowed essential activities to be finished, with value for the firm and its customers [@davison2021]. Lise Justesen and Ursula Plesner give part of this a name: invisible work around digital systems, which connects, compensates and cleans, and tends to stay out of the accounts [@justesen2024]. We read both in abstract. They help us to see the phone call. They do not say that every workaround is good: the same drawer may also have held an order through forgetfulness.

### Three reasonable answers, with the sum for each
**A compulsory field in the CRM, "site ready to receive?", on every sale.** It takes 20 seconds a sale. With 400 sales, that is more than two hours of selling a day. The answer stays with the person who spoke to the customer. The risk is that of any compulsory field: within two weeks the answer will always be "yes", because "no" delays the commission.

**Every order waits for Nilton to release it.** One minute an order is 6 hours and 40 minutes a day. The phone call returns, and the afternoon lorry is over. It undoes the project without saying so.

**Only orders above a hundred trees are born "to be confirmed".** They are 6% of the sales, 24 a day. At three minutes on the phone, that is 72 minutes of Nilton's day. The link still creates the order in seconds, with its reference and all, and the order does not enter the picking list until the site is confirmed. It costs about £12,000 to add a state to the contract. And it costs Cecília the thing she liked best, on her largest sales of all: not depending on anyone.

```svg alt="The closed sale splits: up to 100 trees the order is born released; above that it is born to be confirmed, Nilton calls and asks whether the holes are dug, and a yes leads to the picking list" legenda="Follow the arrow on the right. The order already exists, with a number and a reference, before the phone call. Only the picking waits."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="130" y="12" width="140" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="40.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sale closed</text><path d="M170 58L100.1 92.1" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M92 96L97.9 87.6L102.3 96.6z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M170 58L92 96"/></circle><path d="M230 58L299.9 92.1" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M308 96L297.7 96.6L302.1 87.6z" fill="#a9bdd3"/><text x="66" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">up to 100</text><text x="338" y="84" font-size="15" text-anchor="middle" fill="#facc15">over 100</text><rect x="10" y="98" width="164" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="92.0" y="122.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">order released</text><text x="92.0" y="142.0" font-size="15" text-anchor="middle" fill="#b9c5d2">376 a day</text><rect x="226" y="98" width="164" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><text x="308.0" y="122.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">to be confirmed</text><text x="308.0" y="142.0" font-size="15" text-anchor="middle" fill="#b9c5d2">24 a day</text><path d="M308 154L308.0 181.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M308 190L303.0 181.0L313.0 181.0z" fill="#a9bdd3"/><rect x="226" y="192" width="164" height="56" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="308.0" y="216.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Nilton calls</text><text x="308.0" y="236.0" font-size="15" text-anchor="middle" fill="#b9c5d2">“holes dug?”</text><path d="M226 220L185.0 220.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M176 220L185.0 215.0L185.0 225.0z" fill="#a9bdd3"/><text x="201" y="210" font-size="15" text-anchor="middle" fill="#34d399">yes</text><path d="M92 154L92.0 181.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M92 190L87.0 181.0L97.0 181.0z" fill="#a9bdd3"/><rect x="10" y="192" width="164" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="92.0" y="225.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">picking list</text></svg>
```

This lesson takes the third. Notice what it is: Nilton's knowledge written into the contract, with a limit, an owner and a date for review. The price does not vanish. If the limit of a hundred trees is wrong, the mistake is now official. And Nilton loses the drawer, which was also the place where he decided alone.

What could change the choice? If most confirmations come back "yes" for two months, the limit goes up. If a loss appears below a hundred trees, the limit was not the right variable. It may be the species, or the distance.

::: exercicio Ninety seconds with Aurélio
You have a minute and a half with the director, before the meeting at which he will repeat the story of the forty seconds. Speak aloud and record it. He has to leave knowing what happened, what you propose, what is lost and what you want from him. Do not use the words "resistance", "human error" or "the system". Then compare it with the model.
:::
::: solucao
"Aurélio, before you tell people about the forty seconds: they are true, and on Wednesday they cost 140 trees. The lorry arrived, and the holes had not been dug.

Those two days in the stockroom had a phone call inside them. Nilton used to ask whether the site was ready. We read the figure as slowness, and so did I. The phone call was not in the project.

I propose that orders above a hundred trees are born 'to be confirmed'. That is 24 a day. The other 376 stay at forty seconds. We lose the speed on the largest sales, and Cecília will feel it. It costs £12,000 and takes three weeks. Until then, Nilton goes back to calling, with a list I send him at 15:20.

From you, I need two things today: a yes to the £12,000, and for Nilton to be named at the meeting as the person who found the problem."

**Marking, one point each.** Does it give the loss and the number at the start, without blaming anyone? Does it say what the two days were hiding? Does it own up to your own part? Does it say what is lost, and who feels it? Does it end with a request he can grant on the spot? Take a point off if it went over ninety seconds.
:::

**One step up.** Someone at principal level keeps a question for the next project: *what happens inside the time we are about to cut?* A wait may be a queue, and it may be care. In the report, both are the same number. Someone who directs can read a little deeper. It was Aurélio who asked for "delay by department", and the spreadsheet came out with the stockroom on the first row. Nilton read it before everyone else. From then on, to say that he held orders back on purpose would have sounded like a confession. Nobody was hiding the information the project lacked. It had become too expensive to say.

There is a useful study for this conversation, with a large limitation. Shao Hung Goh and Stephen Eldridge surveyed 568 practitioners of joint sales and operations planning, from 87 countries. What went most closely with good performance was strategic alignment between departments, with a coefficient of 0.44. Formal procedure and timetable had a **negative** effect, of −0.19 [@goh2019, p. 27-28]. It is the opinion of practitioners about their own companies, measured in a single questionnaire. It works as a hypothesis: one more weekly meeting between Cecília and Nilton is no substitute for the two wanting the same thing. Today, one gains by closing, and the other loses by dead trees.

## The link on one page
Fill this in before writing code. This is the nursery's model.

| Item | Answer |
|---|---|
| What we promise | a sale closed by 15:00 has an order by 15:20 |
| Reference | origin, sale code, delivery number: `CRM-V9-1` |
| Where it cannot repeat | unique field in the ERP; copy in a table that is never archived |
| What creates orders | only the door; notice, check and screen use the same one |
| Silence | repeats with the same reference, waiting longer each time |
| "Already there with another amount" | stops and shows both |
| Check | every hour; 15 min of grace; sales with no order number, with no age limit |
| When the ERP does not answer | writes "could not check since 14:00" |
| Who looks at the list | Tadeu; during his holidays, Odete, trained in March |
| Who may switch it off | Nilton, without asking leave, if the picking is wrong |
| How we know it is alive | one test sale a day, which the check has to find |

The last row but one tends to cause surprise. Whoever receives the effect needs a way to stop the intake. If only the link team can switch it off, a mistake at 6 am becomes a lorry at 7.

## How to switch it on without betting the whole nursery
1. **A week of creating nothing.** The link reads the sales and writes down the order it **would** create. Compare with the ones that were typed. The differences show the rules nobody mentioned. This is where the orders held back by Nilton would have appeared: typed two days apart, and only the large ones.
2. **A part that fails on its own.** Only the landscapers of one region, for a week. Typing goes on for the rest. Never both paths for the same sale: the unique reference protects, provided whoever types fills it in too.
3. **A rehearsed outage.** Cut access to the ERP on a quiet morning, with everyone told. Time how long the queue takes to clear and see whether the check said it could not check.
4. **The rest, with a way back agreed.** Set beforehand the number that makes you go back. For instance: more than ten sales with no order at 15:20, for two days.

## Exercises
::: exercicio 1. Which half broke?
Say whether each fact violates "at most one", "at least one, by a deadline" or neither: (a) two lorries in the same square; (b) the customer calls about a purchase the ERP does not know; (c) the dashboard counts 412 notices for 400 sales; (d) the order was born at 5 pm, for a sale made at 14:50.
:::
::: solucao
(a) "At most one", probably. Check first that they are not two deliveries of the same sale. (b) "At least one". (c) Neither: a repeated notice is normal, and the door exists for that. (d) "At least one, by a deadline": the order exists and the promise is broken. Anyone who counts only absent orders does not see this case.
:::

::: exercicio 2. The queue after the outage
The ERP is down from 10:00 to 11:30. 50 sales arrive an hour, and the link creates 90 orders an hour. At what time does the queue clear? How fast would the link need to go to clear it by 12:00?
:::
::: solucao
The queue clears $1.5 \times 50 / (90 - 50) = 1.875$ hours after 11:30: at about 13:22. To clear it in half an hour, $75/(\mu - 50) = 0.5$, so $\mu = 200$ an hour. More than double. Before paying for that, ask whether anybody picks trees between 12:00 and 13:22.
:::

::: exercicio 3. The short window
The check runs once a day, with an hour of grace, and looks at the sales of the last 48 hours. How many nights in a row may it fail without losing any sale? Write down a case that escapes.
:::
::: solucao
None. The window can stand an $S$ of up to $48 - 1 = 47$ hours. One lost night already makes $S = 48$.

A case: the sale closes on Friday, at 23:30, and the notice is lost. The check that runs half an hour later considers it "on its way". The next night's check fails. On the one after that, the sale is 48 and a half hours old and has left the window. Nobody will look for it again. Notice how "48 hours, with a daily check" sounds like a whole day to spare.
:::

::: exercicio 4. A small proof
Show that, if the door guarantees "at most one", running the check twice at the same time, on two machines, spoils nothing. And if the check also **changed** amounts?
:::
::: solucao
Both find the same missing sale and call the door with the same reference. The first creates. The second hears "already there". The result is the same as with one. The proof uses only conditions 1 and 2.

With changes, the conclusion falls. One machine read 400 and the other, which started later, read 450. If the first saves last, the old amount stays. "Create if it does not exist" can be repeated in any order. "Save this amount" depends on the order, and needs a version or an owner.
:::

::: exercicio 5. An agent in place of the link
A supplier proposes replacing the link with an artificial intelligence agent that "reads the sales and creates the orders". Write three requirements, based on what this lesson showed, and say how you would test each one.
:::
::: solucao
Examples that count. **The reference is born in the CRM, and not in the agent.** Test: ask for the same sale twice, in different conversations, and count the orders. Trofimov and Boris Novikov observed, in a small pilot, that identifiers chosen by the model did not reduce the harm, because it invents another one for the same operation [@trofimov2026, p. 1]. **The look-up shows the record.** Test: cut off the ERP's reply after the save and see whether the agent looks for the order of that sale before repeating. **Its report is not the check.** Test: make the agent fail and compare what it said with what the ERP holds. The check is still a program that looks at both ends.
:::

## A qualifying case: the publisher, the shop and the 6 pm email
Lapa Publishing, which is fictional, sells books to schools. Sales close in the CRM. The ERP receives orders from three origins: the link with the CRM, the online shop and a spreadsheet that Zenaide, from customer service, imports at 6 pm with the purchases that arrive by email. The data for September:

| | Sales or purchases at the origin | Orders in the ERP |
|---|---|---|
| CRM | 1,200 | 1,187 |
| Shop | 3,400 | 3,400 |
| Spreadsheet | 260 | 291 |
| **Total** | **4,860** | **4,878** |

- The reference saved in the ERP is the number each origin uses. The CRM uses `10001` upwards; so does the shop.
- The check compares **totals** per day and accepts a difference of up to 1%.
- On 12 September, the shop changed version and sent two days of purchases again.
- Zenaide says that, when the import hangs, "I import it again, and sometimes it takes".
- The sales director wants to scrap the spreadsheet by Friday. The schools in the countryside buy only by email.

Write up to one page: what probably happened on each row, what you check first, what changes in the design and how you answer the director.

::: solucao
**The shop's row looks perfect, and it is the most suspicious.** Sending two days again produced no excess, which suggests that the door refused the repeats. Good. But the reference does not carry the origin, and the two numberings cross. A CRM sale with the same number as a shop purchase would hear "already there". The 13 missing CRM sales may be that. The first query is cheap: of the 13 sales with no order, how many share a number with an order from the shop?

**The spreadsheet has 31 too many.** Zenaide's sentence explains it: a repeated import creates new rows because it carries no reference of its own. It is not carelessness on her part. The program hangs and does not say what has already gone in.

**The total hides everything.** The difference is 18 in 4,860, or 0.37%, within the tolerance. There are at least 44 wrong orders, 13 too few and 31 too many.

**Design.** The reference starts to carry the origin. The spreadsheet gets a number per row, created when the email arrives, and the import answers row by row: created, already there, refused. The check becomes sale by sale. The 31 are compared with the stockroom before anyone cancels them: some may already have left.

**The director.** Scrapping the spreadsheet by Friday solves 31 rows and cuts off 260 purchases by people with no other way in. The short answer: "the spreadsheet was wrong 31 times because the program does not recognise repeats. I can repair it in a week. If it goes, the countryside schools cannot buy, and the fault in the CRM, which nobody has seen, stays". Zenaide has to hear the diagnosis before he does.

**Marking, from 0 to 10.** Suspects the clash of numbering and proposes the query (3). Explains the spreadsheet's excess without blaming the person who imports (2). Shows that the 1% tolerance hid 44 errors, and not 18 (2). Gives an order that protects what may already have left (1). Answers the director with an alternative and with the effect on the schools (2). Whoever bets on another cause for the 13 missing sales earns the three points if they say how they would test it.
:::

## A study that fits in a semester
**Question.** In companies that connected the CRM to the ERP, which informal checks existed in the earlier waiting time, and how many were written into the contract?

**Method.** Six companies that connected the systems in the last year. In each one, draw 40 orders typed before the link that took more than a day. Reconstruct with the people who typed them what happened in between. Classify it as queue, doubt about customer records, conversation with the customer, forgetfulness. Then look for each check in the current contract.

**Threats to validity.** Memory improves the past: whoever lost the task remembers it as care. Compare with phone and message records, where there is permission. Companies with an unsuccessful link may turn the invitation down. Six cases show kinds, and not proportions.

**What would change this lesson.** If almost all the waiting time is queue, the question "what happens inside the time we are about to cut?" is still cheap, and no longer deserves a section.

# lembrar
## What is proved, what was observed and what is a choice
**Proved, with the conditions written down.** A door that saves and refuses in a single step, a reference born with the sale, a check that sees every sale with no order and an answer that arrives one day give one order per sale, and one only. The notice does not enter the proof. The window has to cover the grace period and the longest time between two good checks.

**Observed by others, with limits.** Artificial intelligence agents duplicate much less when they can look up the record, in a laboratory test. A large company named the change of its order system as one of three causes of a bad quarter. Workarounds agreed among employees created value in a multinational.

**Stated by suppliers.** The time limits for retries and for keeping events come from documentation, with a version and a date. They change. Confirm yours.

**Chosen by this lesson.** The link on one page, the limit of a hundred trees, the test sale each day and the order for switching on. They are proposals from the craft, with no experiment to compare them.

**How far we read.** Of the 15 works, 6 were read only in abstract: Ramalingam and Vaswani; Davison and colleagues; Justesen and Plesner; Homburg and colleagues; Hendricks and colleagues; Said. The others were read in part or in full, as the list states.

## The debate: one path with a guarantee or two imperfect paths?
Some people would rather invest everything in transport. A means of delivery that keeps, repeats and confirms, properly configured, would make the check unnecessary. The argument is a good one: fewer pieces, fewer places to go wrong.

The other side says that no transport knows what **should** have been sent. If the rule that triggers the notice has a defect and ignores sales of one kind, the transport delivers to perfection everything it received. Devam Gupta describes the same choice in messaging systems connected to CRMs: one path by notice, another by periodic query, and a write that gives the same result in whatever order. He argues for the property in the text and brings no measurements [@gupta2026, p. 5].

This lesson keeps both paths, for a practical reason. The first belongs to the technology team. The second speaks the language of sales and of the stockroom: "these three sales have no order". It is the only piece of the design that Cecília and Nilton can read without an interpreter.

## Who talks to whom once the paper is gone
The link also changes a relationship. Christian Homburg and colleagues studied the border between marketing and sales in 337 European companies. The most successful configurations had strong structural links between the two departments [@homburg2008]. The study is not about stock or systems, and we read the abstract. The bridge is ours: when the only link between two departments was a paper that somebody carried, automating the paper may end the link. It pays to arrange on purpose the meeting that used to happen out of need.

## Open questions
::: aberto How do you discover the rule nobody wrote down, before automating?
The week of creating nothing shows differences in the result. It does not show the question Nilton asked and that almost always ended in "yes". **How to investigate:** in two similar branches, one connects the systems after watching the work for three days, and the other after interviews. Count the rules found and the losses over three months. **Threat:** people who are watched work differently.
:::
::: aberto Where should the identity of the operation come from when the caller is a model?
Trofimov and Novikov conclude that neither the identifier given by the model nor the content of the call is enough, and leave the question open [@trofimov2026, p. 4]. **How to investigate:** compare the identity born in the system of origin with the one the agent's environment works out, in tasks with legitimate repeats. **Threat:** laboratory tasks have fewer equal purchases than an afternoon in September.
:::

## What would make this lesson change its advice
- If the two systems come to save in the **same** database, one transaction solves it, and half the design goes.
- If the sale may change every day after closing, creating is no longer the centre. The contract needs a version, and the check compares versions.
- If the check spends a year finding zero and the test sale is always found, run it once a day. Do not switch it off: the year in which it finds nothing is the year in which nobody remembers why it exists.

## Four sentences to take away
1. The key deals with what came too often; the check, with what did not come.
2. The notice buys speed. The guarantee lives in the other pieces.
3. Ask "is there an order for this sale?", and never only "how many are there?".
4. Before cutting a waiting time, find out what somebody was doing inside it.
