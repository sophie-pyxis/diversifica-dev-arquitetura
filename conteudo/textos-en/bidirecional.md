# ideia
## Two arrows in a drawing can hide three projects

The first pass showed a sale of 3 sacks that vanished with no error at all. Before choosing a rule to prevent that, you need to know whether the case really is two-way synchronisation. Often it is not.

When someone draws one arrow from the old system to the new one and another coming back, they may be talking about three things:

| What the arrows carry | Example at Mercado Ipê | Can there be a conflict? |
|---|---|---|
| Different rows | Rice is written only in the shop; beans, only in delivery | No, as long as the split is respected |
| Different columns | The shop writes the price; delivery writes the weight | Not in the same column, but possibly in a rule that uses both |
| The same field of the same row | Shop and delivery both write the quantity of rice | Yes |

Only the third row is two-way in the sense of this lesson. The first two are two one-way flows that share a pipe.

::: definicao Two-way data
A piece of data (one row and one field, such as *quantity of rice*) is two-way when there is a moment in which both systems accept a write to it **before** knowing about the other's latest write. What defines it is permission, and not habit. If delivery may write the rice and never has, the data is already two-way; the conflict has not happened yet, that is all.
:::

This definition has a practical consequence: the right question in a review is never "does the copy run both ways?". It is "for each field, who is able to write today, and what stops the other side?". A verbal agreement does not stop anyone. A permission removed in the database does.

Three words are also used as synonyms, and they are not:

- **Conflict** is the cause: two writes to the same data, neither of which knew about the other.
- **Divergence** is a possible symptom: the two sides show different values after every copy has arrived.
- **Loss** is the damage: a real change no longer counts in the result.

The rice case had a conflict and a loss, and it had no divergence. That is why nobody saw it. Most tools measure divergence, because it is the only one of the three that shows up when you compare two screens.

## The classification that organises the subject asks two questions

In 1996, Jim Gray, Pat Helland, Patrick O'Neil and Dennis Shasha sorted copying schemes by two independent questions [@gray1996, p. 174]. **Who may write?** One owner per object (*master*), or any node that holds a copy (*group*, also called "update anywhere"). **When does the change reach the other copies?** Inside the same transaction (*eager*), or later, in another one (*lazy*).

The synchronisation in a migration nearly always falls in the riskiest quadrant: either side writes, and the copy arrives later. The authors' thesis about that quadrant is harsh. A prototype with two nodes and a light load works well, and the problem only appears when the nodes, the traffic, the time without a connection or the message delay grow [@gray1996, p. 174]. They gave a name to the point at which nobody knows how to repair the copies any more: ***system delusion***. The database is inconsistent and there is no obvious way back.

The way out proposed in the paper is to have owners again. Each object belongs to a node. Someone far away records a **tentative** change, and the owner runs it again on receiving it. The change may be accepted or refused, with the reason [@gray1996, p. 180]. It is the design the first pass chose for Mercado Ipê, under another name.

## The 1993 migration plan already had the problem, and already chose an owner

The idea of keeping two databases alive while a system is replaced was not born with the cloud. A technical report from March 1993, signed by Michael Brodie and Michael Stonebraker, describes how to replace an old system in small steps, with a piece in the middle that translates calls in both directions [@brodie1993]. They call it a *gateway*. When both databases hold the same data, that piece has to maintain rules of the kind "if this item changes here, its counterpart changes there within so much time" [@brodie1993, p. 20].

Two passages of the text have aged very well.

The first is about difficulty. The authors say that coordinating updates between the two databases would be one of the most complex technical challenges of the migration, that the products of the time did not do it and that the work should be left to database specialists [@brodie1993, p. 22].

The second is about ownership. The report describes the plan made for a bank's cash management system, with 1.7 million lines of code under consideration. In the fourth step, part of the data comes to live in the new database, in parallel with the old one. The text then warns that the old environment **is still the system of record**, and that ensuring this is the coordinator's job [@brodie1993, p. 29]. There were two copies, two write paths and one owner.

::: limite What this report proves
It is a plan written by the people who proposed it, and not the measurement of a finished migration. It shows that the problem was known and how two experienced people decided to treat it. It does not show that the plan worked.
:::

## Two states do not tell you what happened

Suppose the shop has a file called `offers` and delivery does not. What happened? Either the shop created the file, or delivery deleted it. Looking at the two folders now gives no answer. Benjamin Pierce and Jérôme Vouillon, who specified the Unison file synchroniser, use this doubt to show why every synchroniser that compares states keeps a third piece of data: the **last state in common**, which they call the *archive* [@pierce2004, p. 4 and 5].

With it you can define a change without guessing: whatever differs from the last common state has changed. You can also define a conflict: the two sides differ from each other, and both differ from the last common state [@pierce2004, p. 7].

::: debate Compare states or keep operations?
**Pierce and Vouillon** start from what an ordinary tool is able to see: the state of both sides and whatever it saved itself last time. Their main promise is not to destroy work. If there is a conflict, the tool stops at that point and leaves the two sides different [@pierce2004, p. 3 and 7].

**Norman Ramsey and Előd Csirmaz** replied that reasoning about states narrows the notion of conflict and builds a single policy into the specification. They propose reasoning about the sequence of operations on each side. Conflict becomes a property you can check: two operations conflict when swapping their order changes the result, or when one makes the other impossible. What is left over is not discarded; it is kept to be resolved later [@ramsey2001, p. 175 and 180].

The two schools find essentially the same conflicts in files, according to Ramsey and Csirmaz themselves. The difference shows up with numbers. With states, 10, 7 and 15 are three numbers. With operations, they are a sale of 3 and a delivery of 5. In a migration where the old system only hands over the final value, you belong to the first school, whether you like it or not.
:::

One observation by the latter two authors applies to any clock-based rule. Even with perfect timestamps, ordering by time would be questionable, because each person decided by looking only at the screen on their own side [@ramsey2001, p. 176]. Whoever wrote later did not write *knowing*.

```svg alt="Three boxes: the last common state, 10, at the top; the shop with 7 and the delivery with 15 below; a question mark between them" legenda="Read from top to bottom. With the two lower numbers alone, you see that they differ. With the upper one, you see that both changed, and that is a conflict."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="120" y="16" width="160" height="58" rx="8" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="38" font-size="15" fill="#a9b7c6" text-anchor="middle">last in common</text><text x="200" y="63" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">10</text><path d="M160 76L104 140M240 76L296 140" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M160 76L104 140"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M240 76L296 140"/></circle><text x="74" y="112" font-size="15" fill="#6aaeff" text-anchor="middle">changed</text><text x="326" y="112" font-size="15" fill="#facc15" text-anchor="middle">changed</text><rect x="24" y="142" width="140" height="58" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="94" y="164" font-size="15" fill="#a9b7c6" text-anchor="middle">shop</text><text x="94" y="190" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">7</text><rect x="236" y="142" width="140" height="58" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="306" y="164" font-size="15" fill="#a9b7c6" text-anchor="middle">delivery</text><text x="306" y="190" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">15</text><text x="200" y="180" font-size="26" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><text x="200" y="224" font-size="15" fill="#fb8b8b" text-anchor="middle">different: so what?</text></svg>
```

## Four neighbours that synchronisation is confused with

**Dual writes.** One program writes in two places, and a crash in between leaves one of them without the write. It is another defect, with another proof, in [aula:duplaescrita]. Here there are two programs, each writing in one place only, and neither of them crashes.

**Read replica.** There is a single place to write, and the copy arrives late. The problem is reading an old value ([aula:replica]). When the replica starts to accept writes, it becomes the subject of this lesson.

**CRDT.** A data type whose merge gives the same result in any order ([aula:crdt]). It resolves divergence by construction. Choosing the type that loses least is still a decision for someone who knows the business.

**Clock.** If the tie-break rule uses the time, everything [aula:relogio] shows about wrong clocks starts to decide who is right.

This lesson keeps what is left between them: what happens when two systems meet that already exist, were written by different teams and hold the same data in different formats.

# imagine
## The sisters are right about the silence and misleading on three points

The party analogy gets the most important thing right. The rule "the list changed last is the one that counts" was agreed in good faith, produces two identical lists and carries off a real change. Nobody lied and nobody was told.

It misleads on three points.

**The sisters can talk.** One looks at the crossed-out name and asks why. Two systems exchange values, and the question "why?" has no field in the message. If the reason matters to the decision, someone has to have kept it beforehand.

**The sisters have the same sheet of paper.** In the two systems of a migration, one list may have 14 columns and the other 40, with names cut short and dates in another format. Each trip is also a translation, and a translation that drops a piece returns a value nobody wrote.

**The party ends.** Someone organising a party can put up with a bad list until Saturday. The temporary synchronisation of a migration can last for years, and each month adds conflicts nobody has counted.

The analogy suggests one cheap repair: keep yesterday's list. With today's two lists and yesterday's, you can see that one sister crossed out Caio and that the other added Duda. Both changes fit together. It is the last common state, on paper.

But notice the limit. If one sister changed "Caio, 1 place" to "Caio, 2 places" and the other changed it to "Caio, 3 places", yesterday's list shows that there was a conflict and does not say how many people are coming. For that you have to ring Caio.

# preveja
## "It hardly ever happens" depends on a multiplication

The most common wrong prediction appears in every meeting on the subject: *the chance of both sides touching the same row at the same time is tiny*. Sometimes that is true. It is worth knowing where the number comes from and when it stops holding.

A real case in which it was true: James Kistler and M. Satyanarayanan measured, in the file system used at their university, how many modifications were made by someone other than the last person to change the file. More than 99% came from the same person. The chance of two different people modifying the same object less than a day apart was at most 0.75% [@kistler1992, p. 20]. With that number, they chose to let everyone write and to deal with conflicts afterwards.

The authors themselves raise objections to what they observed, among them that people may have been cautious with an experimental system [@kistler1992, p. 20]. There is a bigger objection for us, and it is this lesson's own: that number describes **personal files**. A working file has an owner. The balance of a product on the shelf has none; it exists so that many people can change it.

There is a second number, from another world, that points the other way. When software teams join work done in parallel, Gleiph Ghiotto and colleagues cite reports that 10% to 20% of merge attempts end in a conflict that a person has to resolve. Their own study looked at the conflicts in 2,731 open Java projects [@ghiotto2020]. The units are different, and 0.75% should not be compared with 20% as if they were the same measure. The lesson is that the rate depends on how the work is shared out, and not on the tool. A team works on the same file on purpose; a person works on their own.

The sum that replaces the guess fits on one line. If side A writes a row $\lambda_A$ times an hour, side B writes it $\lambda_B$ times an hour, and each change takes a time $d$ to reach the other side, then the average number of pairs that cross per hour is

$$ 2\,\lambda_A\,\lambda_B\,d $$

The proof is in "Line by line". What matters now is the shape: the number is a **product**. If the traffic on both sides doubles, the conflicts quadruple. If the copy that took 5 seconds starts to take 60, they multiply by 12. And if one of the sides does not write, the result is zero, whatever the delay. That zero is the whole argument for a single owner.

## The average hides the rice

The second wrong prediction uses the average: *there are 20,000 writes a day over 10,000 products, two per product; there will be no conflicts*.

Do the sum with a 30-second delay and half the writes on each side. If all products are alike, each gets one write a day from each side, and the total comes to **6.9 conflicts a day**. Now suppose that 100 products (rice, beans, oil) receive half of all the writes. The total is still 20,000. The conflicts go up to **175 a day**, 25 times as many, and nearly all of them in the 100 products that matter most. These are numbers made up for the lesson; the sum is exact for them.

The cause lies in the shape of the product. The total number of conflicts adds up $\lambda_A\lambda_B$ over the products, and a sum of squares grows when the load is concentrated, even if the total stands still. The model by Gray and colleagues warns that it assumes equal access to every object, with no hot spots [@gray1996, p. 175]. In a market, that assumption is wrong on the dangerous side.

## Whoever checks the screens concludes the opposite of what they should

The third prediction: *after a month in service, both databases match; the synchronisation is fine*.

Compare two teams. The first uses "last write wins" and has 175 conflicts a day. The databases match every day, because that is what the rule is for. The second has no rule at all and lets each side apply whatever arrives. Its databases diverge, someone complains and the cause is looked for. The comparison report gives full marks to the team that loses most.

The useful measure is another one: **how many writes were discarded, whose they were and with what value**. It only exists if the tie-break rule leaves a record of the loser. If you keep one thing from this part, keep the request to make of any synchronisation tool: *show me the list of what was discarded yesterday*. An empty list may be excellent news or a missing record, and you need to know which.

## Predicting scale from the pilot

The fourth prediction swaps the size. The pilot with one shop worked, so ten will work. In the model by Gray and colleagues, the reconciliation rate of lazy copying with many owners grows with the **cube** of the number of nodes when the database does not grow with it; ten times as many nodes give a thousand times as many reconciliations [@gray1996, p. 178]. A migration usually has two nodes, and the cube is less frightening. What grows there is the traffic: with each wave, more people write on both sides, and the product $\lambda_A\lambda_B$ reaches its maximum **in the middle of the migration**, when each side has half.

That gives a prediction you can check. If a fraction $x$ of the writes to each row already arrives through the new system, the conflicts are proportional to $x(1-x)$. With 10% migrated, the sum gives 0.09. With 50%, it gives 0.25. The first wave shows little more than a third of the worst day. Anyone who approved the synchronisation on the strength of the first wave has not seen the problem yet.

# rodar
## The same three numbers, three different truths

Copying final values hands the tie-break rule three numbers: the last common state and what each side shows now. The program below sets up three stories from Mercado Ipê that hand over **exactly the same three numbers** and call for different answers. Each change is an addition ("I sold 3") or a fixed value ("I counted the shelf and there are 7").

```python rodar
base = 10
histories = {
    "sale of 3 and delivery of 5": (("add", -3), ("add", 5)),
    "count found 7, delivery of 5": (("set", 7), ("add", 5)),
    "sale of 3, count found 15": (("add", -3), ("set", 15)),
}


def apply(value, change):
    kind, n = change
    return value + n if kind == "add" else n


for name, (in_shop, in_delivery) in histories.items():
    screens = apply(base, in_shop), apply(base, in_delivery)
    shop_first = apply(apply(base, in_shop), in_delivery)
    delivery_first = apply(apply(base, in_delivery), in_shop)
    print(name)
    print("  screens before the copy:", screens)
    print(
        "  shop first:",
        shop_first,
        "| delivery first:",
        delivery_first,
    )
```

Both screens show 7 and 15 in all three stories. What changes is what happened:

- In the first, the right answer is 12, in any order. Two additions do not care about order.
- In the second, the shop **counted** the shelf and found 7. If it counted before the lorry unloaded, there are 12 sacks. If it counted afterwards, there are 7, because the 5 were already on the shelf when it counted.
- In the third, it was delivery that counted, and the right answer is 15 or 12.

A rule that receives only 10, 7 and 15 will give the same answer in all three. So it will be wrong in one of them. This is not a lack of cleverness in the rule, and the next part turns the observation into a proof.

There is one more lesson in the second story. Not even the **operations** are enough. "I counted 7" and "5 arrived" still leave the doubt about which came first *in the world*, and the answer is on the loading bay. That is why a serious stock count records the time at which it was made and which deliveries were already included.

## The crossing formula agrees with the simulation

The second experiment tests the formula from the previous part. Each side writes at random moments, without regard for the other. We count how many pairs, one from each side, fell less than $d$ apart in time.

```python rodar
import random


def simulate(per_hour_a, per_hour_b, delay_s, hours, seed):
    draw = random.Random(seed)
    marks = []
    for side, rate in (("A", per_hour_a), ("B", per_hour_b)):
        t = draw.expovariate(rate)
        while t < hours:
            marks.append((t, side))
            t += draw.expovariate(rate)
    marks.sort()
    window, pairs = delay_s / 3600, 0
    for i, (t, side) in enumerate(marks):
        j = i + 1
        while j < len(marks) and marks[j][0] - t <= window:
            pairs += marks[j][1] != side
            j += 1
    return pairs


cases = ((2, 2, 5), (2, 2, 60), (20, 20, 5), (20, 20, 60))
for a, b, d in cases:
    expected = 2 * a * b * d / 3600 * 1000
    counted = simulate(a, b, d, 1000, 7)
    print(f"{a:>2} and {b:>2} per hour, delay {d:>2} s:", end=" ")
    print(f"formula {expected:>7.1f}, simulated {counted}")
```

Each line simulates a thousand hours, with a fixed seed. In the lines with many events, the formula and the simulation differ by less than 5%. In the first, 11 expected became 15, and that is expected too: a total that averages 11 usually varies by about 3 either way.

Read the lines in pairs. Multiplying the delay by 12 multiplies the conflicts by 12. Multiplying the writes on both sides by 10 multiplies them by 100.

::: limite What the formula assumes
It assumes that the two sides write without coordinating. Real life breaks that assumption in both directions. A customer who uses the app and then telephones the shop creates extra crossings, because the second gesture is caused by the first. Separate shifts create fewer. Treat the formula as the first estimate and measure your own case with the query below.
:::

## Measure your system's crossings with one query

You do not need to switch the synchronisation on to know how many conflicts it would have. You need a record of the writes on both sides, with row, side and time. The query joins the record with itself and looks for pairs from opposite sides within the delay window.

```sql rodar
create table write_log (item text, side text, second integer);
insert into write_log values
  ('rice', 'shop', 100), ('rice', 'delivery', 118),
  ('rice', 'shop', 900), ('rice', 'delivery', 1300),
  ('rice', 'shop', 1750),
  ('beans', 'shop', 400), ('beans', 'delivery', 760),
  ('salt', 'shop', 50), ('salt', 'shop', 60), ('salt', 'shop', 70);
select j.span, l.item, count(*) as crossings
from write_log l
join write_log e
  on e.item = l.item and l.side = 'shop' and e.side = 'delivery'
join (values (30), (600)) as j(span)
  on abs(l.second - e.second) <= j.span
group by all
order by j.span, l.item;
```

Rice appears once with a 30-second window and three times with a 10-minute one. Beans appear only in the larger window. Salt, written many times by one side only, never appears. The table holds made-up data; swap in your own and vary the window.

Two precautions. The times come from two clocks, and a clock error goes straight into the window: add to the window the largest drift you know of. And the query counts **possible** crossings. How many would become losses depends on what each write was doing.

## Choosing the owner changes what the person sees, and not only what the database keeps

The third step compares the rice case in three designs, with what Rosa, at the shop counter, sees in each. The times are made up.

| Design | Rosa sells 3 and the screen shows | One minute later | If the network goes down |
|---|---|---|---|
| Both write, last write wins | 7, at once | 15, with no explanation | She goes on selling, and the bill comes later |
| Only the new system writes; the shop asks and waits | 12, after a round trip | 12 | She cannot sell |
| Only the new system writes; the shop records a tentative request | "7, awaiting confirmation" | 12, confirmed | She goes on, and some requests may be refused |

The third design is the one by Gray and colleagues, with tentative changes that the owner runs again [@gray1996, p. 180]. It does not remove the conflict. It turns a silent loss into a **refusal with an addressee**: someone learns that the sale did not fit, while the customer may still be nearby.

Notice that none of the three is free. The first charges in losses, the second in waiting, and the third in a screen that has to say "this is not certain yet". Choosing means deciding who pays.

# linhas
## When the two sides diverge: the exact condition

The prediction code uses a tie-break rule. Take the rule away for a moment and let each side apply everything that arrives, in the order in which it arrives. That is what an ordinary logical replication does with no conflict handling: the PostgreSQL 19 documentation warns that an incoming update is applied even when the row was changed at the destination itself, and that this is only detected if the recording of commit times is switched on [@pgconflitos]. When does this arrangement end with the sides different?

Three assumptions hold for the whole proof:

1. **Order by origin.** What one side writes reaches the other in the order in which it was written.
2. **Complete delivery.** Every write arrives, once.
3. **Silence at the end.** Writing stops for long enough for everything to arrive.

I say that a write $x$ **saw** the other side's write $y$ when $y$ was already applied on $x$'s side at the moment $x$ was made. Two writes from opposite sides **cross** when neither saw the other.

::: teorema When the sides diverge
Let $a$ be the last write made on side A to a piece of data and $b$ the last made on side B, with no tie-break rule. After everything has arrived, the sides show different values **if, and only if**, $a$ and $b$ crossed and wrote different values. In that case they end up swapped: A shows the value of $b$, and B shows that of $a$.
:::

::: demonstracao
The final value on a side is that of the last write applied there. On side A, the writes applied are those of A, when they are made, and those of B, when they arrive. By assumption 1, the last of B's to arrive is $b$. So the final value at A is that of $a$ or that of $b$: whichever is applied last there. The same holds for B.

*Case 1: $a$ saw $b$.* At A, $b$ was already applied when $a$ was made, and nothing from B arrives after $b$. So the last one applied at A is $a$. At B, the write $b$ was made before $a$ existed, and therefore $a$ arrives after it. Nothing from A arrives after $a$. So the last one at B is also $a$. The sides end up equal.

*Case 2: $b$ saw $a$.* This is case 1 with the names swapped. Both end with $b$.

*Case 3: neither saw the other.* At A, $b$ was not applied when $a$ was made, so it arrives afterwards, and the last one applied at A is $b$. For the same reason, the last at B is $a$. The sides end up swapped, and they differ exactly when the values differ.

*There is no case 4.* If $a$ saw $b$ and $b$ saw $a$, then $b$ was made before $a$ and $a$ before $b$, which is impossible.

The three cases cover everything, and only the third, with different values, gives divergence.
:::

If one of the sides never wrote that data, there is nothing to cross with, and the other side rules. That is the single-owner case, which comes back further on.

The program checks the proof by brute force. For a few writes, it builds **every** possible history (who saw what), runs the copy in each one and compares the result with what the theorem predicted.

```python rodar
from itertools import combinations_with_replacement, product


def run_copy(seen, mine, theirs):
    applied, done = [], 0
    for how_many, own in zip(seen, mine):
        applied += theirs[done:how_many] + [own]
        done = how_many
    return (applied + theirs[done:])[-1]


def count(n, m):
    a = [f"a{i}" for i in range(1, n + 1)]
    b = [f"b{i}" for i in range(1, m + 1)]
    cases = diverge = surprises = 0
    for va, vb in product(
        combinations_with_replacement(range(m + 1), n),
        combinations_with_replacement(range(n + 1), m),
    ):
        cycle = any(va[i] > j and vb[j] > i for i in range(n) for j in range(m))
        if cycle:
            continue
        end_a = run_copy(va, a, b)
        end_b = run_copy(vb, b, a)
        crossed = va[-1] < m and vb[-1] < n
        cases += 1
        diverge += end_a != end_b
        expected = (b[-1], a[-1]) if crossed else (end_a, end_a)
        surprises += (end_a, end_b) != expected
    return cases, diverge, surprises


for n, m in ((1, 1), (2, 1), (2, 2), (3, 2), (3, 3)):
    cases, diverge, surprises = count(n, m)
    print(f"{n} in A, {m} in B: {cases:>3} histories,", end=" ")
    print(f"{diverge:>2} diverge, {surprises} contradict the proof")
```

The right-hand column has to be zero, and it is. The middle one shows something else: with 3 writes on each side, 75 of the 175 histories diverge. That is not a probability, because the histories are not equally likely. It is a warning that divergence does not live in some exotic corner.

```svg alt="Two timelines, shop and delivery; each writes once and the copy arrows cross; at the end the shop shows 15 and the delivery shows 7" legenda="Read from left to right. The two arrows cross: neither write saw the other. With no rule, the values change places."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="12" y="50" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">shop</text><text x="12" y="180" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">delivery</text><path d="M84 60H330" stroke="#6aaeff" stroke-width="3"/><path d="M84 160H330" stroke="#facc15" stroke-width="3"/><path d="M130 60L262 158M150 160L276 62" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 60L262 158"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M150 160L276 62"/></circle><circle cx="130" cy="60" r="8" fill="#6aaeff"/><circle cx="150" cy="160" r="8" fill="#facc15"/><text x="130" y="42" font-size="15" fill="#e6edf3" text-anchor="middle">writes 7</text><text x="150" y="188" font-size="15" fill="#e6edf3" text-anchor="middle">writes 15</text><rect x="336" y="38" width="54" height="44" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="363" y="67" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">15</text><rect x="336" y="138" width="54" height="44" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="363" y="167" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">7</text><text x="363" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">at the end</text><text x="200" y="222" font-size="15" fill="#fb8b8b" text-anchor="middle">neither saw the other: the values swap</text></svg>
```

## Three consequences the proof gives away for free

**Divergence does not repair itself, and the next write hides it.** The sides stay swapped until somebody writes again. When the next write travels without crossing anything, both become equal again (case 1), and the earlier conflict is no longer visible. A comparison made once a week finds only the conflicts in data nobody has touched since.

**Converging at the end does not absolve the middle.** The theorem looks only at the last write on each side. If $a_1$ and $b_1$ crossed and then came $a_2$, which saw both, the sides end up equal. If $a_2$ was calculated from the value that appeared at A, the change that lost at A is lost on both sides.

**The delay does not appear in the statement.** Cutting the delay makes crossings rarer, by the formula $2\lambda_A\lambda_B d$. As long as $d$ is greater than zero and both sides write, case 3 exists. Copying faster lowers the count and does not change the contract.

## Where the 2 in the formula comes from

::: teorema Rate of crossings
Suppose A writes a piece of data at independent moments, $\lambda_A$ times per unit of time on average, and B, $\lambda_B$ times, with no relation between the two. If a change takes $d_{AB}$ to go from A to B and $d_{BA}$ to come back, the average number of crossed pairs per unit of time is $\lambda_A\lambda_B(d_{AB}+d_{BA})$. With equal delays, it is $2\lambda_A\lambda_B d$.
:::

::: demonstracao
Fix a write by A at the instant $t$. A write by B at the instant $s$ crosses it when neither saw the other: A's had not reached B at $s$, that is, $s < t + d_{AB}$; and B's had not reached A at $t$, that is, $s > t - d_{BA}$. The interval for $s$ has length $d_{AB} + d_{BA}$. As B writes without regard for A, the average number of writes by B in that interval is $\lambda_B(d_{AB}+d_{BA})$. In one unit of time there are, on average, $\lambda_A$ writes by A, and the average of a sum is the sum of the averages.
:::

The shape is the same as in the model by Gray and colleagues for nodes that spend some time without a connection. There too the rate grows with the square of the traffic, with the time disconnected and with the inverse of the size of the database [@gray1996, p. 178]. The theorem above is the version for a single piece of data, and so it lets you add up hot and cold data separately.

Copying in a nightly batch fits as well. If the sides exchange everything at each period $P$, all the writes of the same period cross. The average is $(\lambda_A P)(\lambda_B P)$ pairs per period, or $\lambda_A\lambda_B P$ per unit of time. It is the formula with $d = P/2$, which is the average wait until the batch. A daily batch equals a delay of 12 hours: 1,440 times that of 30 seconds.

## Why no rule is right by looking at the values alone

::: teorema Three numbers are not enough
There is no function $f(\text{base}, x, y)$ that receives the last common state and the two current values and returns the right value in every history.
:::

::: demonstracao
Consider these two histories from Mercado Ipê, both with base 10, the shop at 7 and delivery at 15.

*History 1.* The shop sold 3 sacks and delivery received 5. There are 12 sacks.

*History 2.* Delivery received 5 sacks and recorded them. Soon afterwards, with those 5 already on the shelf and before the copy arrived, the shop counted and found 7: there were torn sacks nobody had recorded. There are 7 sacks.

In both, $f$ receives $(10, 7, 15)$. A function returns a single value for the same input. If it returns 12, it is wrong in history 2. If it returns 7, it is wrong in history 1. If it returns any other number, it is wrong in both.
:::

The proof takes a few lines and brings down an enormous number of arguments. When two people defend different rules for the same pair of values, often both are right, each with a different history in mind. The way out is not to find the cleverest rule. It is to take more information to whoever decides (the operation, the reason, the time of the event) or not to let the question arise.

## Why the echo does not stop by itself

The copy usually reads the database's log of writes (this is known as change data capture, or CDC). The program that copies also writes, and its writes go into the same log. If the capture cannot tell them apart, it reads what the copier itself wrote and sends it back.

::: teorema The origin mark stops the echo between two systems
Two systems exchange changes. Each sends the other only the changes **made in it**, and never those it received. If every message arrives exactly once, then each change is applied exactly once on each side. Without that restriction, a single change generates an unlimited number of messages.
:::

::: demonstracao
With the restriction, a change made at A is applied at A when it is made, is sent to B and is applied at B when it arrives. At B it is a received change, so it is not sent. Total: one application on each side and one message. The same holds for B's changes.

Without the restriction, each application generates a message, and each message generates an application on the other side. After $k$ messages there is message $k+1$, for every $k$.
:::

The "exactly once" in the hypothesis does not come free. Networks repeat messages. For final values repetition is harmless; for additions it counts twice. Anyone copying operations needs an identifier for each operation and a memory of what has already been applied ([aula:duplaescrita]).

Products implement the same idea under different names. PostgreSQL lets you ask only for changes that **have no origin**, that is, those born on that very server (`origin = none`) [@pgassinatura]. MariaDB puts the server's number in each event, and by default a server skips the events that carry its own number; the documentation says this is to break infinite loops in circular replication [@mariavars]. AWS DMS writes a mark in an auxiliary table within the same transaction, and the opposite task ignores every transaction that touches that table [@dmscdc].

## Why comparing values does not replace the mark

A common shortcut: "only resend if the value received differs from what is already here". With one change at a time, it works: the change comes back, finds the same value and dies. With two changes close together, it does not. The program below changes an address twice in a row at A. Each pair of digits shows the road number at A and at B, round by round.

```python rodar
def run(mark_origin, rounds):
    a = b = "Road 1"
    to_b, to_a, history = [], [], []
    for address in ("Road 2", "Road 3"):
        a = address
        to_b.append((a, "A"))
    for _ in range(rounds):
        if to_b:
            new, origin = to_b.pop(0)
            if new != b:
                b = new
                if not (mark_origin and origin == "A"):
                    to_a.append((b, origin))
        if to_a:
            new, origin = to_a.pop(0)
            if new != a:
                a = new
                to_b.append((a, origin))
        history.append(a[-1] + b[-1])
    return " ".join(history), len(to_a) + len(to_b)


for mark in (False, True):
    screens, queued = run(mark, 10)
    print(
        "with origin:" if mark else "no origin:  ",
        screens,
        "| still queued:",
        queued,
    )
```

Without the mark, both sides flicker together between Road 2 and Road 3, for ever. The two changes chase each other round the circuit, and each always finds the other's value, which is different. The comparison never holds either of them. Notice the cruel detail: at the end of each round the two screens are **equal**.

This is not only an exercise. The documentation of Heroku Connect, which links a PostgreSQL database to Salesforce in both directions, describes the behaviour under that very name (*flip-flop*) when the same field changes several times in a short while: the old value comes back, goes away and the new one reappears seconds or minutes later. The same page lists deleted records that revive for a time, counters that stop at 2 when they should reach 3 and an update that is lost for good [@herokurapido]. In the case described there, the back and forth ends on the new value. The damage falls on whatever someone wrote during the flicker.

## A translation that drops a piece is an echo too

So far, both sides held the same value. In a migration, each trip translates. The new system keeps the full name; the old one keeps 14 capital letters.

```python rodar
def to_old(name, limit=14):
    return name.upper()[:limit]


def to_new_naive(old, new):
    return old.title()


def to_new_with_memory(old, new):
    return new if to_old(new) == old else old.title()


for way_back in (to_new_naive, to_new_with_memory):
    new = "Maria da Conceição Prado"
    print(way_back.__name__)
    for trip in (1, 2, 3):
        old = to_old(new)
        new = way_back(old, new)
        print(f"  trip {trip}: old {old!r}, new {new!r}")
    print("  the old one corrects:", way_back("MARIA C PRADO", new))
```

```svg alt="A full name goes down to the old system cut to 14 capital letters and returns to the new one cut short" legenda="Follow the arrows. No person changed the name. The way out cut it, and the way back treated the cut as a correction."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="20" y="20" width="360" height="50" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="34" y="40" font-size="15" fill="#34d399" text-anchor="start">new</text><text x="34" y="61" font-size="16" fill="#e6edf3" text-anchor="start">Maria da Conceição Prado</text><path d="M120 72V108" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M120 72V108"/></circle><text x="134" y="95" font-size="15" fill="#a9b7c6" text-anchor="start">translates: 14 capital letters</text><rect x="20" y="110" width="220" height="50" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="34" y="130" font-size="15" fill="#facc15" text-anchor="start">old</text><text x="34" y="151" font-size="16" fill="#e6edf3" text-anchor="start">MARIA DA CONCE</text><path d="M120 162V198" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M120 162V198"/></circle><text x="134" y="185" font-size="15" fill="#a9b7c6" text-anchor="start">naive return</text><rect x="20" y="200" width="360" height="42" rx="8" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="34" y="227" font-size="16" fill="#e6edf3" text-anchor="start">Maria Da Conce</text><text x="366" y="227" font-size="15" fill="#fb8b8b" text-anchor="end">nobody wrote this</text></svg>
```

The first way back destroyed the name. Nobody touched anything: the change went to the old system, came back translated and looked like a correction. The second function solves it by asking a question before writing: *is what came from the old system only the translation of what I already have?* If so, there was no change. When the old system really does correct the name, the correction goes through, and the honest price appears: the new system loses the accents, because the old one never had them.

Nate Foster and colleagues named the two laws that prevent the damage. They call a pair of functions a **lens**: one extracts the reduced view, the other puts that view back into the original. The first law says that putting back with no change does not alter the original. The second says that whatever was put back appears in full on the next reading [@foster2007, p. 6 of the authors' version].

One detail changes the conversation with the business: for the same way out there are **many possible ways back**. If the old system has only the name and the new one has name and nickname, should a correction to the name in the old system keep the nickname, delete it or suggest another? François Bancilhon and Nicolas Spyratos dealt with this in 1981, for database views. The change in the view is translated by holding still the part the view does not show, and the choice of that part **determines the update policy** [@bancilhon1981]. Choosing the way back looks like a programming detail and is a business rule.

::: teorema A well-behaved translation makes no echo
Let $p$ be the translation from new to old and $r(\text{old}, \text{new})$ the way back. If $r(p(n), n) = n$ for every $n$, then a change made in the new system, taken to the old one and brought back does not alter the new one.
:::

::: demonstracao
The new system writes $n$. The old one receives $p(n)$. The way back calculates $r(p(n), n)$, which by hypothesis is $n$. The new system already has $n$, so nothing changes and nothing is resent.
:::

The naive function breaks the hypothesis, because it ignores the second argument. This is the test to write before switching on any synchronisation: for each table, take a thousand real rows from the new system, make the round trip without touching anything and count how many changed. The right number is zero. It is an afternoon's test, and it finds accents, time zones, pence, empty fields that become zero and leading zeros that disappear.

## A single owner: what the proof guarantees and what it does not say

::: teorema With one owner, the copy ends up equal
A piece of data has a single owner. The owner numbers each accepted write: 1, 2, 3 and so on. The copy keeps the number of the version it holds and only applies a change with a larger number. Then, as soon as the last version arrives, the copy equals the owner, even if the messages arrive repeated and out of order. Moreover, every condition the owner checks when writing holds in every value the copy shows.
:::

::: demonstracao
The version kept in the copy never goes down, because only larger numbers are applied. Let $v$ be the last version numbered by the owner. When $v$ arrives, either the copy has a smaller version and applies $v$, or it already had $v$. No larger number exists, so it stays at $v$ from then on, whatever the order of what has yet to arrive. Every value shown by the copy was, at some moment, a value accepted by the owner (or the initial value), and so it meets the condition that was checked.
:::

```python rodar
from itertools import permutations


def owner_receives(requests, minimum=0, start=10):
    value, seen, log = start, set(), []
    for code, change in requests:
        if code in seen:
            continue
        seen.add(code)
        if value + change >= minimum:
            value += change
            log.append((len(log) + 1, value))
    return value, log


def copy_receives(log):
    version, value = 0, 10
    for new, v in log:
        if new > version:
            version, value = new, v
    return value


def test(requests):
    total = equal = negative = 0
    finals = set()
    for arrival in set(permutations(requests)):
        value, log = owner_receives(arrival)
        finals.add(value)
        negative += min(v for _, v in log) < 0
        for delivery in permutations(log + log[:1]):
            total += 1
            equal += copy_receives(delivery) == value
    return total, equal, negative, sorted(finals)


requests = [("p1", -3), ("p2", 5), ("p3", -9), ("p1", -3)]
total, equal, negative, finals = test(requests)
print("deliveries tested:", total)
print("copy equal to the owner:", equal)
print("times the stock went negative:", negative)
print("possible results at the owner:", finals)
```

The program tests every order in which the requests may reach the owner, with one request repeated, and every order of delivery to the copy, with one message repeated. The copy ends up equal to the owner in all 198, and the stock never goes negative.

The last line deserves attention. The owner may end with 3, 6 or 12 sacks, depending on the order in which the requests arrive. **Having an owner does not remove the race; it removes the doubt.** There is one order, it was chosen in one place, and whoever had a request refused was told.

The theorem also leaves three things unsaid: that the copy is up to date now, that a rule involving two pieces of data with different owners is protected, and what happens on the day the owner changes. Changing the owner is the subject of [aula:fonteverdade].

# quebre
## In a ring, whoever leaves the scene leaves ownerless messages behind

The origin mark solves the echo between two systems. Migrations rarely have only two: there is the old one, the new one, the sales app and the reporting database. With three or more, a choice appears.

If each pair has a direct link, the rule "I only send what was born here" still holds. If changes go through a neighbour to reach the other, the neighbour has to pass on what is not its own, and the one that ends the trip is the origin, when the message has gone all the way round. The program shows what happens when the origin has left the ring.

```python rodar
def rounds(ring, origin, ignore=(), limit=12):
    applied = {server: 0 for server in ring}
    i = ring.index(origin) if origin in ring else 0
    for trip in range(1, limit + 1):
        i = (i + 1) % len(ring)
        server = ring[i]
        if server == origin or origin in ignore:
            return applied, f"stopped on trip {trip}"
        applied[server] += 1
    return applied, f"still going round after {limit} trips"


print("whole ring:      ", *rounds([1, 2, 3, 4], origin=3))
print("server 3 has left:", *rounds([1, 2, 4], origin=3))
print(
    "3 on ignore list: ",
    *rounds([1, 2, 4], origin=3, ignore=(3,)),
)
```

```svg alt="A ring of four servers from which number 3 has left; a new link runs from 2 to 4, and a yellow dot goes round 1, 2 and 4" legenda="The yellow dot is a change created by server 3. The one that should end it is no longer on the path."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M92 58H172M204 88V136M172 166H92M60 136V88" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M204 88V136M172 166H92" stroke="#0f1419" stroke-width="4"/><path d="M204 88V136M172 166H92" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 6" fill="none"/><path d="M182 84L84 144" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M60 136V88L60 58H204L60 166V136"/></circle><rect x="30" y="32" width="60" height="52" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="65" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><rect x="174" y="32" width="60" height="52" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="204" y="65" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><rect x="174" y="140" width="60" height="52" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2"/><text x="204" y="173" font-size="20" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><rect x="30" y="140" width="60" height="52" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="173" font-size="20" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="204" y="214" font-size="15" fill="#fb8b8b" text-anchor="middle">gone</text><text x="320" y="70" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">+5</text><text x="320" y="92" font-size="15" fill="#e6edf3" text-anchor="middle">created by 3</text><text x="320" y="112" font-size="15" fill="#e6edf3" text-anchor="middle">only 3 knows</text><text x="320" y="132" font-size="15" fill="#e6edf3" text-anchor="middle">how to end it</text><text x="132" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">the message goes round 1, 2 and 4</text></svg>
```

With server 3 out, nobody recognises its message. It goes round for ever, and the limit of 12 trips belongs only to the example. If the message is an addition, each lap adds again.

MariaDB, for example, breaks the loop because each server skips the events that carry its own number [@mariavars]. The protection lives in the server of origin, and leaves with it. The product also lets you configure a list of servers whose events should be ignored: they are neither kept nor applied [@mariaignora]. Using that list when someone is taken out of the ring is this lesson's reading. The lesson applies to any product: **the plan for switching a system off has to include its messages that are still travelling**. The day the old system is switched off is the day this defect is born.

## Each tie-break rule loses something, and you can say what

The program applies five rules to four cases. In each case, the right answer is known because the story was made up. "Add diff." is the rule that adds up the differences on both sides from the last common state.

```python rodar
cases = {
    "sale and delivery": dict(base=10, A=(1, "add", -3), B=(2, "add", 5), right=12),
    "sale and count": dict(base=10, A=(1, "add", -3), B=(2, "set", 9), right=9),
    "A's clock running late": dict(base=10, A=(1, "set", 8), B=(2, "set", 9), right=8),
    "two sales of the same sack": dict(base=1, A=(1, "add", -1), B=(2, "add", -1), right=0),
}


def value(base, change):
    _, kind, n = change
    return base + n if kind == "add" else n


def last(c, a, b):
    return b if c["B"][0] > c["A"][0] else a


rules = {
    "last": last,
    "A rules": lambda c, a, b: a,
    "larger": lambda c, a, b: max(a, b),
    "smaller": lambda c, a, b: min(a, b),
    "add diff.": lambda c, a, b: a + b - c["base"],
}
print(f"{'':<26}" + "".join(f"{r:>10}" for r in rules) + "   right")
for name, c in cases.items():
    a, b = value(c["base"], c["A"]), value(c["base"], c["B"])
    results = [f(c, a, b) for f in rules.values()]
    marks = [f"{s}{' ok' if s == c['right'] else '   '}" for s in results]
    print(
        f"{name:<26}" + "".join(f"{m:>10}" for m in marks),
        end="",
    )
    print(f"{c['right']:>8}")
```

No column has four right answers that hold up. Read it case by case:

- **Sale and delivery.** Only adding the differences gets it right. All the others pick a side and throw away the other's work.
- **Sale and count.** The count was made after the sale and already includes it. Adding the differences deducts the sale twice.
- **A's clock running late.** Both sides set a value, and A's really was the last, but its clock marks an earlier time. "Last" is wrong because of the clock. "A rules" is right by luck.
- **Two sales of the same sack.** Four columns show zero and earn an "ok". Even so, two people paid for the only sack. The number is right and the service is wrong. The only rule that reveals the problem is the one that "failed": the −1 says that a sack is missing.

The last case is the most important in the table. A tie-break rule repairs **the data**. The promise made to someone outside the system still stands.

| Rule | What it always loses | When it is acceptable |
|---|---|---|
| Last write wins | The other write, whole; and, with a wrong clock, the newer one | The new value replaces the old without depending on it, such as a language preference |
| One side has priority | Everything the weaker side changed during the crossing | The weaker side is a copy that should not write, and the rule only tidies up exceptions |
| Keep the larger (or the smaller) | The meaning: a downward correction never wins | The data moves in one direction only, such as the date of last access |
| Add differences | The guarantee of a limit and the meaning of a count | A counter with no limit, with every operation identified |
| Merge field by field | The rules that tie one field to another | The fields really are independent |
| Keep both versions | The time of whoever will choose, and clarity for whoever reads before that | There is a person with a deadline to choose |
| Refuse the second | The autonomy of the side that was refused | The owner is up, or the person can wait |

When Gray and colleagues wrote, in 1996, a commercial database already offered twelve ready-made rules, with priority by site, by time or by value, besides rules written by its users [@gray1996, p. 179]. The abundance says something. If there were one good rule for every case, the menu would have one item.

## Merging field by field creates a row nobody wrote

Merging by field seems prudent: if the shop changed the price and delivery changed the weight, keep both. Many tools offer this. The defect appears when the fields explain each other.

Marcos moved house. The counter corrected the street, and the app, in the same minute, corrected the postcode to that of another address, where he receives parcels. Each side had a complete and possible address. The merge has one side's street and the other's postcode, and no delivery arrives. Another example: the credit review lowered Rosa's limit to 500 and, on the other side, customer service marked the account as "unrestricted" on the basis of the old limit.

The protection is to decide the **unit of conflict** beforehand: which fields change together or not at all. An address is a unit. So are the limit and the status of the account. Douglas Terry and colleagues reached this conclusion while building Bayou, a system for devices that spent long periods without a connection. In a meeting room diary, looking at the whole file reports too many conflicts; looking at each row reports too few. The real conflict is two meetings in the same room with overlapping times, and only someone who knows diaries knows that [@terry1995, p. 3].

They took the idea all the way. Each write travels with three parts: the change, a **checking question** with the expected answer and a procedure in case the answer is different [@terry1995, p. 4]. A transfer of 100 does not ask whether the balance is still 150. It asks whether there is still at least 100, which is what matters [@terry1995, p. 5]. You can copy that without copying the system: *in place of the value, send the request and the condition under which it still makes sense*.

## Deleting, creating and numbering: three conflicts that are not about values

**Deleting against changing.** The shop deleted the product, and delivery changed its price. If the change arrives afterwards, what should happen? PostgreSQL 19 skips the update when the row no longer exists, and it only tells "deleted by another origin" from "never existed" if two options are switched on to keep the dead rows [@pgconflitos]. Tools that insert when they find nothing do the opposite: the product is born again. Both choices can be defended, and the worst situation is not knowing which one is in use.

**Creating against creating.** Duda registered in the shop and in the app on the same afternoon. There are two records, with two numbers, and no tie-break rule sees them, because the keys are different. There is no conflict in the database. There is an identity problem, solved with a key from the real world and with someone deciding whether two rows are the same person.

**Numbering against numbering.** Both sides create order 1001. Here the key is the same and the things are different. In PostgreSQL, an insert that violates a unique key raises an error and **stops replication** until someone resolves it [@pgconflitos]. MariaDB offers a numbering step and an offset, meant for replication between servers that write: with a step of 2, one generates odd numbers and the other even ones [@mariavars]. In a migration, a range of numbers for each side, agreed before the first day, solves this for far less than any later repair.

## What the products promise, in the right words

The pages below were read on 29 December 2026. Products change; check the version you use.

| Product | What happens in a conflict | What is recorded |
|---|---|---|
| PostgreSQL 19, logical replication | The incoming update is applied; a unique key violation stops everything | A log entry and a count by type; some types need options switched on [@pgconflitos] |
| AWS DMS, in both directions | It neither detects nor resolves; the intended use is data that only one side changes | The documentation says to use data validation to find differences [@dmscdc] |
| DynamoDB, global tables with eventual consistency | The last write wins | The guidance is to choose where writes go, so as to avoid the conflict [@dynamomodos] |
| CouchDB | Keeps both versions and picks the same winner on all sides | The hidden version appears only to those who ask for it [@couchconflitos] |
| Azure SQL Data Sync | The hub wins or the member wins, for the whole group | A service due to retire on 30 September 2027 [@azuresync] |

The DMS row usually comes as a surprise. The page says clearly that the feature is not meant to be a full solution with several owners and describes the use it was made for: data changed by an application on one node is **never** changed by another on the other node [@dmscdc]. In other words, the "bidirectional" tool was designed for two one-way flows.

The CouchDB row deserves both the praise and the warning. No version is destroyed. But an ordinary read returns the winner with no sign that there is another, and the documentation itself says that, if nobody merges the versions, the hidden change will in effect have been lost [@couchconflitos]. Keeping the loser only helps if someone looks.

The Azure row brings a lesson of another kind. The temporary synchronisation can last longer than the product that performs it.

## 954 writes, and a team to look at them

In October 2018, a network interruption led two GitHub data centres to accept writes that the other did not have. The lesson [aula:replica] tells the story. What matters here is what was left over. In one of the busiest database clusters, 954 writes stayed on one side only. The company described the work that followed: analysing the records and separating what a program could reconcile from what would require talking to people. Part of it had already been solved by those who used the service, who noticed the gap and repeated the action [@github2018].

Three things to take away. The crossing time was short and the list still had hundreds of items. There was a list only because the records had been preserved. And part of the repair was done for free by the people who had been harmed, which rarely appears in the project's accounts.

## Pix chose an owner and wrote the rule down

In Pix, the Brazilian instant payment system, a person's key lives in a central directory at the Central Bank, called DICT. Each institution also keeps a database of its own. That makes hundreds of copies, with different programs. The operating manual leaves no room for "last write wins": what exists only in the directory must be added to the participant's database; what exists only at the participant must be removed; and, if the values differ, the correction is made in the participant's database, **exactly as recorded in DICT** [@dict2026, p. 62].

The deletion flow shows the order that goes with this choice. The institution asks DICT for the deletion, DICT checks and deletes, and only after the confirmation does the institution update its own database [@dict2026, p. 18]. First the owner, then the copy. The check between the databases, which is ingenious, is in [aula:reconciliar].

The case has one condition your company may not have: a regulator with the authority to say who rules. Inside a company, that authority has to be agreed, and doing so is harder than installing the copy.

## When the owner costs more than the conflict

Preferring one owner is not a dogma, and you can do the sum that overturns it. Call $w$ the cost of a write that has to wait for the owner: the extra second, the screen that does not respond when the owner is down. Call $L$ the cost of a change lost in a crossing. The side that is not the owner writes $\lambda_B$ times a day, and the owning side, $\lambda_A$ times.

With one owner, you pay $\lambda_B w$ a day. With both directions, you pay $2\lambda_A\lambda_B d\,L$. The owner is cheaper when

$$ \frac{L}{w} > \frac{1}{2\,\lambda_A\,d} $$

The $\lambda_B$ has disappeared. It does not matter how often the other side writes; what matters is the owner's frequency and the delay. Two examples, with a 30-second delay:

- **Rice**, written 50 times a day on the owning side: the threshold is 28.8. If a lost sale costs more than 29 waits, the owner pays off. It nearly always does.
- **Telephone number**, written once a year on the owning side: the threshold is over 525,000. Losing a change of number would have to cost more than half a million waits.

The second sum seems to absolve both directions for data that stands still. It absolves them on one condition: the changes have to be independent. When the same person tells both channels on the same day, the crossing is no longer rare. The sum also assumes an average value for $L$, and there are losses an average does not make up for, such as the allergy that vanished from a patient's record. Use the inequality to find the fields that are **not worth fighting over**, and spend your energy on the others.

## What if both schemas used a single database?

There is a way out that is hardly ever mentioned in the meeting. Kai Herrmann and colleagues built a prototype in which two versions of the schema live together over **one** set of data. Each application sees its own tables, which are views, and triggers generated by a program translate the writes. The data is stored on one side only, and the administrator can switch that side later [@herrmann2017, p. 1 and 4 of the arXiv version].

Without two copies there are no crossings. The problem that remains is translation, dealt with by the laws of lenses. The limit is plain: both versions have to fit in the same database. An old system on another kind of machine is left out. When the "migration" is a change of schema within the same database, it is worth asking the question before installing any copy; the path with two versions in service is in [aula:expandir].

## Who pays for the change that vanished

Silent loss has an address. The loser is nearly always whoever was on the weaker side: the person served by telephone, the shop with poor internet, the one who corrected their details at the counter because they do not use the app. If the rule is "digital wins", it decides against a group of people without ever saying so.

Pierce and Vouillon touch on the same question when they comment on a system that chose by time. If a file changes at the same time in Calcutta and in San Francisco, and the versions meet in the small hours in Johannesburg, **who should be told?** [@pierce2004, p. 6]. They acknowledge that, with tens of thousands of copies, doing something may be better than stopping. But the question stands, and in a migration the answer is usually a name and a telephone number nobody wrote down.

Two obligations follow, and both are this lesson's own. First: every discarded write is kept with its value, time, origin and reason. A master's dissertation from the University of São Paulo proposes a model in that direction, with metadata and several versions of the data, so that a wrong resolution can be audited and corrected later, destroying nothing; the abstract reports its use in integrating two real systems [@duarte2011]. Second: if the discarded change came from a person, that person is told. A "we could not save your change" is far less of a nuisance than a delivery to the old street.

# agora
## A one-page inventory, before choosing any tool

Set aside an afternoon and one person from each system. For each field that appears on both sides, fill in a row. This is the sheet for Mercado Ipê, with made-up data:

| Field | Who writes today | Crossings in 7 days (60 s window) | If a change is lost | Decision |
|---|---|---|---|---|
| Quantity | Shop and delivery | 212 | Sells what does not exist | Owner: new. The shop sends a request |
| Price | Shop | 0 | Charges the wrong amount | Owner: old. Remove delivery's permission |
| Weight | Delivery | 0 | Wrong freight | Owner: new |
| Customer's telephone | Shop and app | 3 | Cannot send word | Owner: new. The shop writes through a screen of the new system |
| Note | Shop and delivery | 9 | Little | Two columns, one per side |

The last row shows the cheapest repair of all: **it was not the same data**. The shop made notes about the product, and delivery, about the route. With a column for each, the conflict ceases to exist. Look for this case before discussing rules.

The middle column comes from the query in "Watch it run". If there is no record to run the query on, that is the first task, and it depends on no new tool.

## One more column: where each value comes from

The technical echo, which the origin mark stops, has a relative that no tool stops. A team works out a number, writes it to another system and, months later, someone else on the same team reads that field as if it were news from outside. The change did not go round between two databases. It went round between two people who had not spoken.

In the author's practice, which is experience and not research, Mercado Ipê's sheet gains a column before any debate about owners: the **direction** of the field, seen from whoever is reading. There are three marks.

| Mark | What it means | What you may do with the field |
|---|---|---|
| **Born there** | Someone types or measures it in that system | Read it as a source |
| **Passes through** | It came from a third system | Go to the third |
| **Ours** | A process of this team wrote it | Do not read it back. Use the data that formed it |

The W3C standard for describing provenance separates ideas close to these: generation, which is producing something new; derivation, which links the result to what was used; and attribution, which links the result to someone responsible [@provdm]. The sheet asks the three in meeting language. Who produced it? From what? Who answers for it?

Filling it in took an afternoon. Four fields were done in ten minutes. The fifth brought the room to a halt.

The field was called **customer class**: A, B or C. Jonas, from the shop, uses the class to decide who may pay later. Noemi, from delivery, uses it to choose who receives first. Jonas said that delivery writes it. Noemi said that the shop does. Both were telling the truth about what they knew. And neither wanted the field, because **whoever appears as the owner starts receiving the complaint** from the customer who dropped from A to C.

Marshall Van Alstyne, Erik Brynjolfsson and Stuart Madnick studied why so many efforts to standardise databases fail. A typical reason, they say, is that departments lacked incentives or needed more local autonomy [@vanalstyne1993]. We read the abstract of the working paper. It helps you read the scene without accusing anyone: Jonas and Noemi were not running away from work. They were refusing a cost that came with nothing in return.

Iolanda, who recommends the architecture and manages neither of them, saw three ways out.

- **Name an owner on the spot.** It completes the sheet and creates an owner on paper, who does not know how to correct the value.
- **Copy the field as it is, for now.** The report comes out on time, with a number nobody defends.
- **Leave the field out, with a date**, until someone finds out who writes it.

She chose the third. The report by class was three weeks late, and Noemi, who needed it, was unhappy with good reason. Iolanda wrote the reason on the sheet and the name of the person who would investigate: her own.

The log of writes gave the answer. In thirty days, the class had changed 412 times, always at 2 a.m., always from the same account: a routine belonging to the integration team itself, built two years earlier, which worked out the class from late deliveries. **The field was ours.** The shop was refusing credit to customers because delivery had been late with them, and nobody in the cooperative had decided that.

The next meeting was shorter. The question was no longer who would be left with a problem, but which rule the cooperative wanted. Jonas and Noemi found that they needed two classes, with two names. As with the notes on the sheet, here too **it was not the same data**.

::: exercicio The line nobody wants
In a meeting, two departments each say that the other writes the field "supplier status". The project is due on Friday. Write what you say in the room, in up to four sentences, and what you put on the sheet.
:::

::: solucao
**In the room.** "So today we do not know who writes it, and that is already a finding. I will not put down anyone's name unless that person can correct the value. The field stays out of Friday's delivery. I will look in the log of writes and come back on Wednesday with the account that changes it."

**On the sheet.** Direction: unknown. Owner: open. Who investigates and by when. What goes without the field, and who has been told.

**Criteria.** Did you treat both answers as sincere? Did you refuse an owner for show? Did you take on the investigation with a date, instead of leaving it "to the departments"? Did you warn those who lose by waiting? Anyone who wrote "owner: to be defined" and stopped there has created a line that will look the same a year from now.
:::

A principal takes a rule from this case into the next design: every calculated field carries, in its name or description, the process that calculates it. A director worries about another part. For two years, a credit rule applied to the members of the cooperative without anyone having approved it.

## If both directions are unavoidable, seven items

1. The reason is written down, with an end date. "Temporary" with no date is not temporary.
2. The change carries its origin, an identifier and the time of the event.
3. The round trip of a thousand real rows, with nothing changed, alters zero rows.
4. The unit of conflict is defined for each group of fields.
5. The loser is kept, and there is a daily list of what was discarded.
6. The list has a person responsible and a deadline.
7. The switch-off plan deals with the messages of the system that is leaving.

If the team cannot meet item 5, the rule is "lose silently", whatever its name on the settings screen.

## The list of what was discarded arrives with the name of the person who lost
Item 5 asks for a daily list. This is the first one Mercado Ipê received, on a Tuesday, with made-up numbers in summary:

| Who wrote | Writes that day | Discarded |
|---|---|---|
| Counter, user Rosa | 310 | 19 |
| Counter, other people | 190 | 12 |
| App | 640 | 6 |

Ulisses, who looks after the app, reads it and concludes out loud: "Rosa needs training". Lourdes, who runs the counter, asks for the list to stop going round.

### Do the sum again before taking sides
Rosa lost 19 out of 310, or 6.1%. The rest of the counter lost 12 out of 190, or 6.3%. She appears more because **she does more of the work**. And the counter as a whole loses 6.2%, against 0.9% for the app, for a reason the table does not tell: the rule in force says that, at a crossing, the app wins. The 31 changes of telephone and address were discarded by a design decision. Rosa typed them correctly. The app's 6 lost to another write from the app itself.

Every row of the list was true. The column that explained the others was missing.

Derek Heraghty, Sidney Dekker and Andrew Rae showed how this changes what readers decide. They told the story of the same building-site accident in three ways to 93 people in the construction industry and asked each for three recommendations. In the traditional account, centred on human error, 27.6% of the proposals were aimed at people. In the one describing the system, 8%; in the one bringing several versions, 5.2%. Only readers of the first asked for punishment, in four proposals [@heraghty2018, p. 3 and 5-6]. There is a serious limit: the other two accounts also carried more information. Style and content came mixed. And answering a questionnaire is not the same as deciding in your own company [@heraghty2018, p. 7-8].

Ulisses read an account with a single line. He concluded what it invited him to conclude.

### Three interests, and one list that serves everyone badly
**Ulisses** answers for an indicator of conflicts a day. He chose "the app wins" because it was the shortest rule to explain, and nobody showed him what it cost.

**Lourdes** has seen a report turn into a league table before. She wants to hide the names to protect the team. If she succeeds, the only clue to who must be called back disappears too.

**Rosa** wants the list more than either of them. On Tuesday she told nineteen people "there, I have corrected it". It was untrue, and she did not know.

Iolanda, who recommends the architecture, proposes two sheets in place of one. Management's sheet shows rule, field, channel and quantity, with no user. The other goes to whoever wrote, with their own losses only and each customer's contact, to repair the same day. If someone's rate is three times their colleagues', Lourdes talks to that person in private.

It remains to decide who pays. There are 31 calls of six minutes each: 186 minutes, a little over three hours a day. Iolanda suggests they come out of the hours **of the area that chose the rule**. Ulisses protests. Two weeks later, he is the one who brings a new rule: the address gets one owner, and the counter sends a request.

**What was lost.** A real typing problem, spread across several people, will take longer to show on management's sheet. And for two weeks the app team had three hours fewer a day.

::: exercicio Which column is missing?
Every day a call centre receives: "changes rejected by agent: Davi 22, Marli 9, Jonas 4". Say which two columns you ask for before any conclusion, and rewrite the report's opening sentence.
:::
::: solucao
Columns: each person's total of changes, to turn the count into a rate, and the rule that rejected each one. Without the first, the list measures volume. Without the second, it makes the person the author of a decision taken by the system. A possible opening: "Yesterday the system discarded 35 changes. In 30 of them, the rule was 'the central register prevails'. The agents have already received their own lists, so that they can tell the customers".

**Marking, from 0 to 5.** Asks for the total per person (1). Asks for the rule (1). The system is the subject of the discarding in the sentence (1). Says who tells the customer (1). Keeps a private path for the case in which the problem really is the person's (1).
:::

**One step up.** A principal reads "the app wins" as a sentence about people: the telephone number of someone who does not use an app is worth less. They ask that every tie-break rule show, beside it, who loses by it. Those who run the organisation recognise two things of their own in the list: the motto "digital first", approved on a slide, and an indicator that rewarded Ulisses for having few conflicts, and not for losing few changes.

## Exercises, from recognition to qualifying exam

::: exercicio 1. Is it two-way?
Say whether there is two-way data in each case. (a) The old system writes customers with even numbers, and the new one, with odd numbers; a filter at the entrance guarantees it. (b) Both sides write the e-mail address, and "in practice only the new one uses it". (c) The old system writes the limit; the new one writes the account status; a rule forbids status "open" with a limit of zero.
:::

::: solucao
(a) No. These are two one-way flows, as long as the filter exists. (b) Yes. What counts is permission. Remove the old system's, and it stops being so. (c) No field is two-way, but the **rule** is: each side can make a change that is valid from what it sees, and the combination can break the rule. Either both fields get the same owner, or someone checks the rule afterwards and deals with the violations.
:::

::: exercicio 2. The telephone sum
Each customer's telephone number changes, on average, once a year on each side, without coordination. There are 2 million customers, and the copy takes 10 seconds. How many crossings a year do you expect? And if the copy is a daily batch?
:::

::: solucao
A year has 31,536,000 seconds. Per customer, $2 \times 1 \times 1 \times 10/31{,}536{,}000 \approx 6.34 \times 10^{-7}$. For 2 million, about **1.27 a year**. With a daily batch, the average delay is 12 hours, 4,320 times as long, and the sum gives about **5,479 a year**.

The assumption of independence is the weak part. People who change their number tell both channels on the same day, and that creates crossings the formula does not see. The difference is that, in that case, both sides usually write the same value.
:::

::: exercicio 3. Predict the ending
With no tie-break rule, A writes 1, then 2. B writes 9. The copy of 1 reaches B before B writes 9. The copy of 9 reaches A after A writes 2. What does each side show at the end?
:::

::: solucao
The last writes are $a$ = 2 and $b$ = 9. Write 2 did not see 9, which arrived afterwards. Write 9 saw 1; did it see 2? The copy of 2 reaches B after that of 1, and we still need to know whether 2 was already at B when B wrote. The question does not say, and that is what decides. If 2 had already reached B, then 9 saw 2, and both end with 9. If not, the last writes crossed, and they end up swapped: A with 9 and B with 2.

The exercise leaves out a piece of information on purpose. In a real incident, it is the time at which each change **arrived**, and not only the time at which it was made. Keep both.
:::

::: exercicio 4. Test the way back
Write the translation of an amount in pounds with four decimal places (new) to whole pence (old) and the way back. Show a value for which the naive way back alters the new system. Then write the way back that obeys the first law.
:::

::: solucao
With $p(n)$ equal to $n$ rounded to pence and the naive way back $r(c, n) = c$, the price per kilo 3.4567 goes out as 3.46 and comes back as 3.46. The new system changed without anyone asking. The correct way back is: if $p(n) = c$, return $n$; otherwise, return $c$. So 3.4567 stays as it is, and a correction by the old system to 3.50 goes through.

One case remains to be discussed with the business: the old system "corrected" it to 3.46, really meaning 3.4600. The function does not notice, because 3.46 is already the translation of what exists. That loss is inherent in a poorer format. It has to be accepted in writing or avoided by removing the old system's permission to write.
:::

::: exercicio 5. Three systems
Shop, delivery and app exchange changes. Delivery sits in the middle: shop and app talk only to it. Does the rule "I only send what was born here" work? Propose one that does and prove that it ends.
:::

::: solucao
It does not. A change from the shop reaches delivery, which does not pass it on, and the app never finds out.

New rule: each change carries its origin; whoever receives it passes it on to all neighbours **except the one that sent it**. The link between the three is a line: shop, delivery, app. In a layout with no cycles, a message that never goes back the way it came can only move away from the origin. As there is a finite number of systems and no path goes through the same one twice, it stops. And it reaches all of them, because there is a path to each.

The proof uses the absence of cycles. If someone links the shop straight to the app "to make it faster", a triangle appears, the message can go round, and once again the origin has to end it, or each system has to remember what it has already applied.
:::

::: exercicio 6. The worst split
Prove that dividing the writes to a piece of data into parts $x$ and $1-x$ between the two sides, with the total fixed, gives the most crossings at $x = 1/2$.
:::

::: solucao
With total $\lambda$, the rate is $2\,x\lambda\,(1-x)\lambda\,d = 2\lambda^2 d\,x(1-x)$. Write $x = 1/2 + e$. Then $x(1-x) = 1/4 - e^2$, which is largest when $e = 0$. The maximum is $\lambda^2 d/2$, and the rate is zero at $x=0$ and $x=1$, the two single-owner cases.
:::

## A qualifying case: the cooperative that does not want to choose

::: exercicio The decision on three fields
Cooperativa Jatobá, a fictional one, has 40,000 members. The old system serves 60 rural branches; the new one serves the app. The migration will last 18 months. A 30-day survey, with a 2-minute window, found:

| Field | Writes in the old system | Writes in the new one | Crossings measured | Crossings by the formula |
|---|---|---|---|---|
| Address | 900 | 700 | 41 | less than 1 |
| Credit limit | 1,200 | 1,100 | 6 | less than 1 |
| Reward points | 210,000 | 190,000 | 5,300 | 92 |

Twelve branches lose their connection for some hours every week. The director of customer service wants both directions for everything, "so that nobody stands idle". The director of risk wants the old system stopped now. The data team warns that the clock at some branches is wrong by up to 40 seconds.

Write a one-page recommendation: the decision for each field, what the numbers support and do not support, what you would measure first and what you would say to each director.
:::

::: solucao A defensible answer, with marking criteria
**What the numbers say.** The formula column assumes independence and an equal load across members. Check the one for points: per member, in 30 days, there are 5.25 and 4.75 writes; $2 \times 5.25 \times 4.75 \times 2/43{,}200 \times 40{,}000 \approx 92$. The measured figure is 57 times as large. The difference is not noise. Either there are a few very active members, or the same purchase writes on both sides. The two causes call for different repairs, and the first measurement is to tell them apart. For the address, the likely explanation is a person correcting it in the app while talking to the branch.

**One possible decision.** *Points*: send operations with an identifier ("plus 30, purchase 881"), and not the total. Additions accept any order. Redemption, which must not leave the balance negative, goes to a single owner. *Limit*: one owner, from the first day. Six crossings in 30 days look like few, but each can release credit it should not, and a branch without a connection works with a small ceiling agreed in advance. *Address*: owner in the new system; the branch records a tentative request, and the whole address is the unit.

**What does not hold up.** "Both directions for everything" loses points and limits silently. "Stop the old system now" leaves the branches without a connection unserved. "Last write wins", with clocks that are wrong by 40 seconds in a window of 120, decides wrongly in part of the cases.

**Another defensible answer** keeps the old system as owner of everything in the first months, with the app sending requests, and reverses it branch by branch. It costs waiting in the app and simplifies operations. It is better if the team is small.

**Criteria.** (1) Decides by field, and not for the whole system. (2) Notices that measured and calculated figures disagree and does not discard either without a reason. (3) Treats the missing connection as a real constraint. (4) Says what is lost in the option chosen. (5) Defines who receives the list of discarded changes. (6) Sets an end date. An answer that picks a tool and names no loss does not pass.
:::

## A research project that fits in one term

**Question.** How far does the formula $2\lambda_A\lambda_B d$, with independence, underestimate the crossings of real edits?

**Data.** The public edit history of a collaborative database, with row, person and time. Split the people into two fixed groups at random and treat each group as a "side". There is no real synchronisation; there is a simulation of what it would find.

**Method.** For each object, calculate the rate on each side and the prediction for several windows. Compare it with the count. Then add two corrections, one at a time: a rate that varies over the day and a rate that varies between objects. Record how much of the difference each explains. What is left is a candidate for "one edit provokes the other".

**Threats to validity.** The random split of people does not reproduce the division between shop and app. Robots that edit in bulk may dominate the count and need to be counted apart. Edits reverted soon afterwards are, in themselves, a form of conflict already resolved. And a collaborative database is not a stockroom: the result speaks of the prediction method, and not of your business.

**What would make a difference.** If the two corrections explain nearly everything, the query in "Watch it run" and the formula per object are enough for planning. If they do not, the estimate before the migration has to come from measurement, and the formula serves only as a floor.

# lembrar
## What is proved, what was measured and what is a choice

**Proved in this lesson, with the hypotheses written down.** With no rule, the sides end up different exactly when the last writes crossed with different values, and they end up swapped. No rule that receives only the last common state and the two values is right in every history. The origin mark ends the echo between two systems. With an owner that numbers the versions, the copy ends up equal to it under any order of delivery.

**Measured by other people.** In a university's files, two people writing the same object less than a day apart stayed at or below 0.75% [@kistler1992, p. 20]. In this search we did not find a study that measures the conflict rate in temporary synchronisations between an old system and a new one. It is a gap in our reading, and not a claim that nobody has measured it.

**A choice.** Preferring a single owner is this lesson's recommendation. It swaps a loss nobody sees for a dependency everybody sees. Where the dependency is unacceptable, the swap is a bad one.

## When both directions are the right choice

The debate that runs through thirty years of texts is this. Gray and colleagues say that free copying with many owners is unstable and ask for owners [@gray1996]. Terry and colleagues built a system in which any copy writes, because people were working away from the network, and gave the application the task of recognising and resolving the conflict [@terry1995, p. 3].

The two positions are closer than they look. In Bayou, writes begin as tentative, and **one server designated as the primary** decides the definitive order [@terry1995, p. 6]. In Gray's design, tentative changes are redone at the owner. Both groups let the person work far away, and both have one place that has the last word. The disagreement is about what is shown before it.

AWS guidance for DynamoDB arrives at a similar division by another route. Writing to any Region suits operations that can be repeated without harm and cases where the next value does not depend on the current one. For the rest, the page suggests writing to a single Region, or giving each item a home Region [@dynamomodos].

That leaves a short criterion. Both directions work when **at least one** of these sentences is true, and the team can prove it:

- the new value does not depend on the old one, and losing the old one hurts nobody;
- the operations add up in any order, carry an identifier and there is no limit to respect;
- the person needs to work without a connection, and there is an owner that confirms afterwards.

## Open problems, and how to begin

::: aberto Resolving several linked conflicts
Előd and Laszlo Csirmaz point out that synchronisers resolve one conflict at a time, without considering the effect of each decision on the conflicts that follow. In 2022 they gave a complete description for **two** copies of a theoretical file system: every acceptable outcome and the order in which the decisions affect one another. They leave open parts of the case with folder attributes and with links between files, and they discuss the extension to three or more copies [@csirmaz2022, p. 1, 20 and 21].

*How to investigate.* Translate the model to tables with foreign keys. Question: which conflicts between parent and child are affected by the decision on the parent? Method: enumerate small cases by program, as we did with the histories, before trying to prove anything. Threat: business rules that are not keys fall outside the model.
:::

::: aberto Two schema versions with parts that do not synchronise
Jumpei Tanaka and colleagues deal with schemas that live together and each hold data the other does not have. In a preliminary report, they show that the round-trip laws are not enough: every possible update on one side also needs a defined translation on the other, and that requires extra functions [@tanaka2019, p. 1]. What is missing is how much of that can be generated automatically in company schemas.

*How to investigate.* Take ten tables from a real migration, write the translations and count how many satisfy the two laws and how many have updates with no translation. The useful result is the list of reasons.
:::

::: aberto Translating when the sides disagree about the format
The Cambria project essay shows the case of a field that was "one person responsible" and became "several". If the old program deletes the person, what happens to the others? Clearing them all undoes the work of people who do not even appear on the old screen; removing only the first makes a name appear that nobody chose [@litt2020]. The authors describe the options and do not point to one that is right in every case.

*How to investigate.* It is a question about people. Show the options to those who use the old screen, ask them to predict what will happen and measure which one surprises them least.
:::

## What would make this lesson change its advice

A study of several real migrations, measuring losses before and after adopting an owner, could show that the cost of waiting and of downtime exceeds that of lost changes. That would be good news for those who defend both directions, and the recommendation would come to depend on that number.

The advice would also change with a tool that showed, with no extra work, each discarded write to the person who made it. Much of the argument against two-way synchronisation is an argument against silence.

## Four sentences to take away

1. Equal screens say that the copy worked, and not that the number is right.
2. Conflict is a product: bring one side to zero, and it ends.
3. The origin mark stops the echo; it does not choose who is right.
4. If the tool does not show what it discarded yesterday, it discarded it silently.
