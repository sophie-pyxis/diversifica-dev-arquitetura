# ideia
## Translating means preserving meaning, and format is the smaller part
The short lesson converts `£90.00` into 9,000 pence. There are three layers in that sentence, and each fails in its own way.

- **Notation.** Comma or point, day or month first in a date, XML or JSON. The error usually shows at once: the program can't read it.
- **Structure.** A field `address` on one side; street, number and town on the other. The error shows when a piece is missing.
- **Meaning.** Does the price include tax? Does the delivery time count working days? Is the weight in kilos? Here the program reads, converts and carries on. Nothing warns you.

Hohpe and Woolf divide the work in another way, into four layers that run from transport to the structure of the data, so that you can swap one without touching the others [@hohpewoolf2003, p. 87-90]. It is a good division for building pieces. It gives meaning no layer of its own, and meaning turns up inside the others: two departments divide the country into different regions, and a code from one may have no match in the other [@hohpewoolf2003, p. 88]. This lesson divides by the way the error shows itself, and so sets meaning apart.

::: definicao Correct translator
Let $\llbracket a \rrbracket_A$ be the meaning of message $a$ under the agreement for format $A$, and likewise for $B$. The translator $t: A \to B$ is **correct** if, for every message $a$ it accepts,
$$ \llbracket t(a) \rrbracket_B = \llbracket a \rrbracket_A $$
It is **lossless** if messages with different meanings never become the same message.
:::

**The definition has an awkward consequence.** Both sides of the equation refer to agreements that aren't in the message. A test that looks only at the input text and the output text has no way of proving that the translator is correct. Someone has to say what each field means.

## Where the idea of a piece in the middle comes from
In 1992, Wiederhold proposed **mediators**: modules between applications and databases that use knowledge about the data to produce information. When different databases are combined, he said, the major concern is the mismatch in representation and structure; the mediator simplifies, reduces, merges and explains [@wiederhold1992]. This lesson's translator and aggregator are two jobs he placed in the same piece.

Goh and colleagues disagreed about when the conflict should be found. Instead of someone listing all the differences beforehand, each system declares its own context, such as currency and scale, and a mediator compares the declarations and reconciles the conflicts when the query goes by [@goh1999]. The practical difference is large. In the first way, every new pair calls for study. In the second, each system describes itself once, and the cost moves to keeping the descriptions true.

Another line of work automated the earlier question: which field here corresponds to which field there? The technical name is schema matching. Mergen, in a master's dissertation at the Federal University of Rio Grande do Sul, dealt with the case between XML and tables, and describes manual work on large schemas as costly and error-prone [@mergen2005]. Rodrigues, at the Federal University of Amazonas, combined active learning with help from specialists, called on only when necessary, and reached an average F-measure of 0.64 [@rodrigues2013]. That measure combines correct matches and omissions; 1 would be perfect. The number says that the machine helps and that somebody checks.

## Aggregating is deciding with incomplete information
Hohpe described the aggregator in 2002 with a question that still rules: the channel guarantees that the message arrives, but not when; how long should you wait [@hohpe2002, p. 13-14]? He listed four answers: wait for all; wait for a fixed time; keep the first; or wait for a time and leave early if a good enough reply appears.

::: definicao Aggregator
An aggregator is defined by three choices: the **correlation**, which says which group a message belongs to; the **completeness**, which says when the group closes; and the **combination** $\oplus$, which turns the parts into a result.
:::

The three choices come from Hohpe and Woolf [@hohpewoolf2003, p. 270]; the notation is the lesson's. The book also adds a fifth way of closing to the 2002 list: a business fact ends the group [@hohpewoolf2003, p. 273]. If the quotes are there to fill the six o'clock lorry, what closes the group is the notice "lorry has left", and not a timer. On the day the departure is late, the closing is late with it, and nobody touches the program.

**People who study data streams** reached the same point by another road. Tucker and colleagues noticed that two kinds of operation don't suit an endless stream: those that keep state without limit, and those that answer only after reading everything. The way out was to put marks in the stream itself that say "this section has ended" [@tucker2003]. The 2015 paper on the Dataflow model went further and asked for a change of attitude: to live on the assumption that we will never know whether all the data has arrived [@akidau2015, p. 1792]. Their first design principle is never to rely on any notion of completeness [@akidau2015, p. 1801]. The lesson's aggregator, with a deadline and a list of who was missing, is a small version of that attitude.

# imagine
## The present shows the deadline well and hides the second decision
The story of the present shows clearly where the deadline comes from: the shop that closes, not the slowest cousin. It hides three things.

Money that arrives later needs a destination. With the present, you give it back or keep it. In a system, the late reply reaches a group that has already closed, and someone decided, perhaps without noticing, what happens to it.

The cousins are known. You know who is missing because you wrote the list. When the question goes to a topic, where nobody knows who is listening, "who is missing?" has no answer.

And you remember the collection even if you sleep. An aggregator that keeps its groups only in the program's memory forgets everything when it restarts.

# preveja
## The average for each source misleads about the whole
If each carrier replies in time 95% of the time, intuition says that the whole is close to that too. With independent replies, the chance of **all** of them arriving is the product:

$$ \Pr[\text{all by } t] = \prod_{i=1}^{n} F_i(t) $$

where $F_i(t)$ is the chance that source $i$ replies by time $t$. With three sources at 95%, that gives 86%. With ten, 60%. With fifty, 8%. This is why large systems need techniques that tolerate variation in latency [@dean2013]. The lesson [aula:cauda] develops this sum. What matters here is the effect on the closing rule: "wait for all" is a rule that gets worse by itself with every new partner.

## Everyone assumes the other side kept to the agreement
The most expensive wrong prediction in this lesson has an official report. In September 1999, the Mars Climate Orbiter probe was lost on arriving at Mars. The ground program that calculated the effect of the thrusters delivered values in pound-force seconds. The interface specification asked for newton seconds, and those who modelled the trajectory assumed it had been followed [@nasa1999, p. 6, 16].

Two details matter to anyone who writes translators. The specification existed and defined the format **and** the unit; it wasn't followed [@nasa1999, p. 16]. And there were signs. There was concern about differences between navigation solutions during the northern spring and summer of that year, and the differences were reported only informally [@nasa1999, p. 13]. Correct documentation doesn't prevent the error, and a plausible number raises no alarm.

# rodar
## The deadline has a best value, and it depends on what waiting costs
The short lesson fixed 800 milliseconds. Why not 400, or 2,000? Waiting longer brings more replies, and each extra reply improves the result by less.

A small model shows the shape. Suppose there are five carriers. Each replies after an exponential time with mean 400 ms. Prices are independent and uniform between 80 and 120. The lowest of $k$ such prices has expected value $80 + 40/(k+1)$. The number of replies by time $t$ follows a binomial. With no reply at all, the purchase costs 120.

```python rodar
from math import comb, exp


def expected_price(t, n=5, mean=400):
    arrived = 1 - exp(-t / mean)
    total = (1 - arrived) ** n * 120
    for k in range(1, n + 1):
        total += comb(n, k) * arrived**k * (1 - arrived) ** (n - k) * (80 + 40 / (k + 1))
    return total


for t in (100, 200, 400, 800, 1600, 3200):
    print(f"{t:>4} ms: expected price {expected_price(t):.2f}")

for cost in (0.005, 0.02):
    best = min(range(50, 4001, 10), key=lambda t: expected_price(t) + cost * t)
    print(f"if each ms costs {cost}: close at {best} ms")
```

From 100 to 400 ms, the expected price falls by nearly 13. From 800 to 3,200, it falls by about 1. The best deadline is the one at which one more millisecond of waiting saves on the price what it costs in lost customers. When the cost of waiting is four times higher, the deadline shrinks.

The model is invented and leaves a great deal out. Real replies are neither exponential nor independent: a slow network delays them all together. What it teaches is the right question to take to the meeting. Instead of "what is the deadline?", ask "how much do we lose per millisecond of waiting, and how much do we gain per extra reply?". Both numbers can be measured.

## The deadline in the middle is shorter than the deadline at the edge
The screen waits for 800 ms. The aggregator can't use all 800: it still has to combine and reply. Kumar and colleagues studied this case in search engines and data analytics, where aggregators form a tree. If an aggregator misses the deadline, **everything** it gathered is ignored by the level above [@kumar2015, p. 1]. Waiting too long, there, costs more than waiting too little.

Write $F_1$ for the time of a source and $F_2$ for the time between closing and reaching the screen. With a total deadline $D$ and closing at $t$, the expected fraction of replies that get used is

$$ Q(t) = F_1(t) \cdot F_2(D - t) $$

```python rodar
from math import exp


def used(t, D=800, source=100, back=300):
    return (1 - exp(-t / source)) * (1 - exp(-(D - t) / back))


best = max(range(801), key=used)
for name, t in (("proportional to mean", 200), ("half", 400), ("best", best)):
    print(f"{name:<21} closes at {t} ms: {used(t):.1%}")
```

The rule that splits the deadline in proportion to the averages looks fair and isn't the best. Half is worse still. The system by Kumar and colleagues learns the distribution of times during the query itself, from the first replies, and adjusts the wait. They report an average improvement of more than 100% in the quality of the response, measured as the fraction of outputs included, with latency distributions from three companies [@kumar2015, p. 1, 4]. The gain is over the proportional split, with tight deadlines. Where there is time to spare, any rule will do.

```svg alt="Timeline from zero to 800 milliseconds. The aggregator collects replies from zero to 273, closes and uses the rest to combine and return. A reply arriving at 500 is within the screen's deadline, but after closing" legenda="Read from left to right. Closing, in yellow, comes before the screen's deadline, in red. The reply at 500 ms arrived within the screen's deadline and still doesn't count: there would no longer be time to return it safely."
<svg viewBox="0 0 400 210"><rect width="400" height="210" rx="12" fill="#0f1419"/>
<text x="20" y="28" font-size="15" fill="#34d399">collect</text><text x="152" y="28" font-size="15" fill="#6aaeff">combine and return</text>
<rect x="20" y="38" width="123" height="40" rx="4" fill="#34d399" opacity="0.35"/><rect x="143" y="38" width="237" height="40" rx="4" fill="#6aaeff" opacity="0.25"/>
<path d="M20 100 H380" stroke="#a9b7c6" stroke-width="2"/>
<path d="M143 34 V114" stroke="#facc15" stroke-width="3"/><text x="143" y="134" font-size="15" fill="#facc15" text-anchor="middle">closes: 273</text>
<path d="M380 34 V114" stroke="#fb8b8b" stroke-width="3"/><text x="384" y="134" font-size="15" fill="#fb8b8b" text-anchor="end">screen: 800</text>
<circle cx="50" cy="100" r="8" fill="#34d399"/><circle cx="92" cy="100" r="8" fill="#34d399"/>
<circle cx="245" cy="100" r="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="245" y="134" font-size="15" fill="#e6edf3" text-anchor="middle">500</text>
<circle cx="28" cy="166" r="7" fill="#34d399"/><text x="42" y="171" font-size="15" fill="#e6edf3">counts</text>
<circle cx="28" cy="192" r="7" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="42" y="197" font-size="15" fill="#e6edf3">late: needs a destination</text></svg>
```

## How much memory the open groups take
If $\lambda$ groups arrive per second and none stays open longer than $T$ seconds, Little's law gives the average number of open groups: at most $\lambda T$. With 200 quotes per second and a deadline of 0.8 s, that is up to 160 groups. At the same rate with a deadline of one day, it is more than 17 million. The short lesson's rule, "when the wait goes from seconds to days, change the piece", has this sum behind it.

# linhas
## The combination must survive reordering and repetition
The lesson's program stores quotes by source and picks the lowest. It works for any order of arrival. That isn't luck: it comes from properties of $\min$.

::: teorema Order of arrival doesn't matter
Let $\oplus$ be an associative and commutative operation. Then the result of combining $x_1, \dots, x_n$, one at a time, is the same for every order of arrival and for every way of combining parts already combined.
:::

::: demonstracao
Swapping two neighbours doesn't change the result: with $s$ accumulated before them, $(s \oplus x) \oplus y = s \oplus (x \oplus y) = s \oplus (y \oplus x) = (s \oplus y) \oplus x$. The start of the line, with nothing accumulated, is commutativity itself. Every order can be reached from another by swapping neighbours. The grouping doesn't matter because of associativity.
:::

::: teorema Repetition doesn't matter
If, in addition, $x \oplus x = x$ for every $x$, the result depends only on the **set** of values: receiving a value twice changes nothing.
:::

::: demonstracao
By the previous theorem, move the second copy next to the first. The two become one. Repeat until no copies are left.
:::

**Idempotence** is the name of the second property. $\min$, $\max$ and set union have it. Sum and count don't. The lesson's broken aggregator counted messages, and counting doesn't survive repetition. The repair replaced the count with a union of sources, which does. It works as a method: **if the operation isn't idempotent, store the identity of the parts and apply the operation only at the end.**

## What can be summarised and what forces you to keep everything
If there are many parts, you want to keep a summary, not all of them. It isn't always possible. Gray and colleagues divided aggregate functions into three classes, in a paper on summaries in databases [@gray1997, p. 10-11]:

| Class | What to keep per group | Examples |
|---|---|---|
| Distributive | One value, of the same type as the result | sum, count, minimum, maximum |
| Algebraic | A fixed number of values | mean, with sum and count; standard deviation |
| Holistic | No fixed limit in general | median, most frequent value |

The mean is the classic trap. The mean of the means of two batches is right only when the batches have the same size. Whoever keeps sum and count is always right. The median of two batches, on the other hand, can't be obtained from the two medians: you have to go back to the data or accept an approximation.

```python rodar
from statistics import mean, median

morning, afternoon = [10, 10, 10, 10], [50, 90]
print("mean of means:", mean([mean(morning), mean(afternoon)]))
print("right mean:", round((sum(morning) + sum(afternoon)) / (len(morning) + len(afternoon)), 2))
print(
    "median of medians:",
    median([median(morning), median(afternoon)]),
    "| right median:",
    median(morning + afternoon),
)
```

Before accepting an aggregator with several levels, ask about the class of the function. If it is holistic, the lower level can't summarise without loss.

## What to do when the destination asks for what the source doesn't have
The north carrier doesn't give a delivery time, and the common format has the field `delivery_days`. What does the translator put there? The theory of **data exchange** studied this question. Fagin, Kolaitis, Miller and Popa start from rules of the kind "if there is this in the source, there is that in the target", and observe that they hardly ever determine the target completely: there may be many solutions, or none [@fagin2005, p. 90-91].

::: definicao Labelled null and universal solution
A **labelled null** is a value that says "there is something here, and I don't know what". A solution is **universal** when it can be turned into any other solution by replacing the nulls with values, without touching the known values [@fagin2005, p. 98].
:::

The universal solution is the one that claims nothing beyond what the rules require. Putting zero in `delivery_days` also satisfies the rule "there is a delivery time", but it claims a fact nobody supplied. In the paper's example, solutions like that are rejected for containing extra information [@fagin2005, p. 97].

The gain shows when you ask questions. An answer is **certain** when it appears in every possible solution.

::: teorema Positive queries on the universal solution [@fagin2005, p. 94]
Let $J$ be a universal solution and $q$ a query made only with equality, join and union. The certain answers of $q$ are exactly the answers of $q$ on $J$ that contain no null.
:::

::: demonstracao
**Every answer without nulls is certain.** Let $t$ be an answer of $q$ on $J$, without nulls, obtained from a set of rows. Given another solution $J'$, there is a replacement of nulls $h$ that takes each row of $J$ to a row of $J'$. The equalities used by $q$ still hold after $h$, because equal values go to equal values. So $h(t)$ is an answer on $J'$. As $t$ has no nulls, $h(t) = t$.

**Every certain answer appears in $J$ without nulls.** It appears in $J$, because $J$ is a solution. If it contained a null, renaming that null would give another solution in which it doesn't appear, and it would not be certain.
:::

```sql rodar
create table with_null as select * from (values ('north', null), ('south', 2), ('east', 5)) t(source, delivery_days);
create table with_zero as select source, coalesce(delivery_days, 0) as delivery_days from with_null;

select 'null' as choice, count(*) filter (where delivery_days <= 3) as fast_delivery,
       round(avg(delivery_days), 2) as average_days, count(*) - count(delivery_days) as not_given
from with_null
union all
select 'zero', count(*) filter (where delivery_days <= 3), round(avg(delivery_days), 2), count(*) - count(delivery_days)
from with_zero order by choice;
```

With zero, north became the fastest delivery, and the average time fell. The translator invented a commercial advantage.

The theorem has a limit. With queries that say **different from**, the guarantee vanishes, and the authors prove that in certain cases no ordinary query on the universal solution returns the certain answers [@fagin2005, p. 95]. In practice: "which ones don't deliver in 5 days?" has three honest answers: yes, no and don't know. SQL returns the first two and omits the third in silence.

## There and back: the laws and the test
A lossless translator lets you return. If there is a $u$ with $u(t(a)) = a$ for every $a$, nothing was lost; and if nothing is lost, that $u$ exists, because each output comes from a single input.

Many useful translators lose something on purpose: the screen doesn't show the carrier's internal code. If someone corrects the price on the screen, how do you update the original without erasing the code? Foster and colleagues studied such pairs, under the name **lenses**. The way there, $\text{get}(c)$, extracts the view. The way back, $\text{put}(a, c)$, receives the altered view **and** the original [@foster2007, p. 2].

::: definicao Well-behaved lens
$$ \text{put}(\text{get}(c), c) = c \qquad\qquad \text{get}(\text{put}(a, c)) = a $$
The first law says that saving without having changed anything changes nothing. The second says that what was saved is what is seen [@foster2007, p. 3].
:::

::: lema A way back that confuses views is wrong
In a well-behaved lens, if $a \neq a'$, then $\text{put}(a, c) \neq \text{put}(a', c')$ for any originals $c$ and $c'$.
:::

::: demonstracao
If they were equal, applying $\text{get}$ to both sides would give, by the second law, $a = a'$.
:::

**The lemma gives a quick test**, and the authors say they used it many times to discard candidates [@foster2007, p. 8]. Find two different views that save the same original, and the lens is broken. The program below checks the two laws on a correct lens and on another that looks correct.

```python rodar
def get(c):
    return {"source": c["source"], "pence": c["pence"]}


def put(a, c):
    return {**c, **a}


def bad_put(a, c):
    return {"source": a["source"], "pence": a["pence"], "code": None}


original = {"source": "south", "pence": 8700, "code": "TX-9"}
changed = {"source": "south", "pence": 8500}

for name, back in (("put", put), ("bad_put", bad_put)):
    first = back(get(original), original) == original
    second = get(back(changed, original)) == changed
    print(f"{name}: no change changes nothing: {first}; what is saved is what is seen: {second}")
```

The second version passes the second law and fails the first: opening and saving without editing already erases the code. Many synchronisation faults are this one.

There is a third law, which is optional: saving twice is the same as saving only the last one. The authors themselves leave it out of some constructions, and give a legitimate example that breaks it: a lens that adds 1 to the version number with each change [@foster2007, p. 7]. If your destination keeps a version or a history, don't demand the third.

For lossless translators, the test doesn't depend on anyone writing examples by hand. Generate messages, translate, come back and compare.

```python rodar
import random


def to_pence(text):
    return int(text.replace("£", "").replace(",", "").replace(".", ""))


def to_text(pence):
    pounds, rest = divmod(pence, 100)
    return f"£{pounds:,}.{rest:02d}"


def find_failure(there, back, attempts=5_000):
    r = random.Random(3)
    for _ in range(attempts):
        original = r.randrange(0, 1_000_000)
        if there(back(original)) != original:
            return original
    return None


print("with whole numbers:", find_failure(to_pence, to_text))
truncated = find_failure(lambda pounds: int(pounds * 100), lambda p: p / 100)
print("with floating point, fails at:", truncated, "->", int(truncated / 100 * 100))
```

The second pair uses a number with decimal places and cuts instead of rounding. The test finds a value that comes back one penny smaller. Nobody would write that case by hand.

The limit of the test lies in the definition at the start of the lesson. A translator that confuses kilos and pounds in both directions passes the round trip and is still wrong. The laws prove that nothing was lost by accident. They don't prove that the meaning was preserved.

## The format will change: who updates first
Today's agreement isn't tomorrow's. Think of a format as the set of messages it accepts. A new version is **backward compatible** when a reader using the new one understands what was written with the old. It is **forward compatible** when a reader using the old one understands what was written with the new.

::: teorema Order of deployment
Suppose that a reader using a format understands exactly the messages in its set, that $V$ is the old set and $N$ the new one. If $V \subseteq N$, updating **all the readers** first and the writers afterwards never produces an unreadable message. If $N \subseteq V$, the safe order is the opposite.
:::

::: demonstracao
Case $V \subseteq N$. While the readers are being replaced, only $V$ is written. Old readers understand $V$, and new ones understand $N \supseteq V$. When the writers begin to use $N$, all the readers are already new. The other case is the same, with the roles exchanged: the writers move first to $N \subseteq V$, which old readers understand.
:::

If neither contains the other, there is no safe order, and both formats have to be kept for a time. The rule holds for a gradual change with no old messages in store. In a channel that keeps seven days, the old writers go on "speaking" for seven days after they are switched off.

Viotti and Kinderkhedia tested in practice what each change does in seven binary formats. Four rows of the result, for two of them [@viotti2022, p. 82-85]:

| Change | Avro | Protocol Buffers |
|---|---|---|
| Add an optional field at the end | Compatible both ways | Compatible both ways |
| Add a required field | Forward only | Doesn't apply |
| Replace a value with a list of that value | Error on reading | Backward compatible |
| Increase the size of an integer | Backward compatible | Backward compatible |

The most dangerous row doesn't fit in the table. Changing a field's **default value** was incompatible in every format where it applied, and with no error at all: writer and reader begin to disagree in silence [@viotti2022, p. 83-84]. Avro explains why: the default is used only on reading, when the field is missing [@avro, section Schema Record]. If the reader changes the default of `tax_included` from false to true, the whole of the past changes its meaning.

The authors also found changes that work by accident, without the documentation promising it. Their advice is to test each change before deploying [@viotti2022, p. 83]. And in Protocol Buffers a field is recognised by its **number**: deleting a field and reusing the number makes old messages be read with the new meaning. The documentation tells you to reserve the deleted number [@protobuf, section Deleting Fields].

Does this happen often? A 2026 survey examined public histories of formats, including Kafka's protocol and gRPC. Of 372 file changes, 184 broke compatibility according to the authors' rule [@alpay2026, p. 3]. The collections were chosen for having many breakages, and the rule is a declared approximation. The proportion doesn't hold for your company. What it shows is that mature projects, with careful people, break formats too.

## Rounding early costs you in the sum
Translating often includes rounding. Where should the rounding go?

::: teorema Error of rounding before adding
If each of $n$ values is rounded to the nearest penny before the sum, the error of the total is at most $n/2$ pence, and that limit is reached. Rounding only the total is wrong by at most half a penny.
:::

::: demonstracao
Each rounding is wrong by at most half a penny, and the error of the sum is the sum of the errors; by the triangle inequality, at most $n \cdot \tfrac12$. If every value ends in exactly half a penny and the rule rounds up, all are wrong in the same direction, and the total is $n/2$. In the second case there is a single rounding.
:::

**With 10,000 items**, the worst case is 50 pounds. Most of the time the errors partly cancel out, and the total looks right, which delays discovery. The conclusion isn't "never round early". An invoice adds items that have already been rounded, because each line is a document. The conclusion is that the point of rounding is a business rule, and the translator has to know it.

## The clock, the crash and the late reply
The challenge in the short lesson ended with a warning: the group closes only when another message arrives. An aggregator that can stand on its own handles three events, in three situations.

| Event | Open group | Closed group | Unknown group |
|---|---|---|---|
| A part arrives | Stores it; closes if complete | Records it as late | Opens the group and sets the deadline |
| The clock runs out | Closes with what there is and says what was missing | Ignores | Ignores |
| The program restarts | Reloads and resets the timer | Reloads the closed mark | Nothing to do |

Four consequences are often missing from the design.

- **The deadline is stored, not only the duration.** If the program stores "800 ms from now" and restarts, the group gains extra time with every crash. Store the instant at which it expires.
- **The part is acknowledged only after being stored.** Acknowledging to the channel and crashing before writing loses the part. Writing and crashing before acknowledging repeats it, and the key by source absorbs that.
- **The closed mark has a deadline too.** It exists to recognise late arrivals. Keeping it for ever makes memory grow; erasing it early lets the late reply open a ghost group with a single part. Choose a time longer than the longest delay you have measured. Keeping only the fact that the group closed, without its content, makes that margin cheap [@hohpewoolf2003, p. 271].
- **The request with no reply at all has to expire too.** In the table, the group is born with the first part. If none arrives, there is no group, no deadline, and nobody is told. Hohpe and Woolf describe the variant in which the aggregator receives a copy of the request beforehand and knows what to expect [@hohpewoolf2003, p. 274]. The deadline then runs from the moment of sending. The link with the case of zero replies is the lesson's.

# quebre
## The probe, read as a translator fault
It is worth returning to the NASA report with this lesson's words. The factor between pound-force and newtons is 4.45. The navigation program underestimated the effect of the thrusters by that factor [@nasa1999, p. 16]. Each error was small. Added up over nine months, they left the trajectory about 170 km lower than planned on arrival at Mars [@nasa1999, p. 7]. The aggregator, here, was the trajectory itself: a sum of terms in the wrong unit.

The board separated the **root cause** from the **contributing causes**. The root was the failure to use metric units in the code. The eight contributing causes include inadequate communication between parts of the project, a navigation team unfamiliar with the spacecraft, insufficient training and a verification process that didn't deal well with ground software [@nasa1999, p. 7]. The report adds that mistakes occur on projects, and that processes are normally expected to catch them first.

The reading for a designer: a tested translator would not have been enough, but a **type** with a unit would have helped. Compare three contracts:

1. `impulse: 12.5` forces you to read the documentation.
2. `impulse_newton_second: 12.5` puts the unit where everybody passes.
3. `{"value": "12.5", "unit": "N.s"}` lets the translator refuse what it doesn't know.

The third costs more bytes and one check per message. For values that add up over months, it is cheap.

## Tolerating odd input charges you later
There is an old piece of advice: be strict when sending and tolerant when receiving. RFC 9413, from the Internet Architecture Board, revisits it and describes what it does over time. If implementations accept what lies outside the standard, new ones have a strong incentive to accept it too, and the fault becomes the standard in practice [@rfc9413, section 4.2]. The text recognises that tolerance may be necessary for a while, above all when there is no way of repairing the other side.

Applied to the translator: the `kiosk` that sends `9` with no unit has three possible destinations. Guessing helps today and creates an agreement nobody wrote. Refusing protects you and passes the problem to the sender. Setting it aside and raising an alert is the middle way. The choice depends on who can repair the source, and how soon.

::: debate Tolerant reader or strict contract?
Those who defend the tolerant reader want a new field not to break consumers. Those who defend the strict contract want a wrong field not to get through. They are talking about different things. **Ignoring an unknown field** is tolerance that preserves the meaning of what you use. **Filling a missing field with zero** is tolerance that invents meaning. The first is usually a good rule. The second is the probe again, on a small scale. The distinction is the lesson's own; the RFC deals with protocols in general.
:::

## The missing reply isn't missing at random
"I show the best price among those that arrived" sounds neutral. It is neutral only if delay and price are unrelated. If the cheaper carriers also reply more slowly, perhaps because their systems are plainer, the deadline always chooses the expensive ones.

```sql rodar
create table quote as select * from (values
  ('north', 120, 90), ('south', 430, 87), ('west', 300, 92), ('east', 950, 79), ('hills', 1100, 81)) t(source, ms, price);

select deadline, count(price) as replies, min(price) as best, round(avg(price), 2) as average
from (values (500), (800), (2000)) p(deadline)
left join quote on ms <= deadline
group by deadline order by deadline;
```

With this invented data, raising the deadline from 500 to 800 changes nothing. Raising it to 2,000 lowers the best price by 8. Whoever measures only the fraction of replies received doesn't see that. Record the price of the late replies too, even if the screen doesn't use them: it is the only way to know what the deadline is costing. It is also a good destination for the reply that came late.

The same care applies to reports. An average worked out over those who replied describes those who replied. Write the number of absentees alongside, as the line printed by the lesson's program did.

## The agreement nobody wrote
Lercher and colleagues interviewed 17 people, in 11 companies, about how interfaces between microservices evolve. Thirteen used events. Only three documented event communication explicitly, and one used a specification made for the purpose [@lercher2023, p. 5-6]. The authors' explanation is that events travel between internal services, whose maintainers are known.

The translator is the one who pays for that saving. Without a document, the meaning of each field is discovered by reading examples, and an example doesn't show what is forbidden. The group is small and was recruited through the researchers' contacts, which limits generalisation. It serves as a question for your next review: where is it written what `delivery_days` means?

## Before the program, the translator was Edinalva
Between two systems that don't understand each other there is almost always a person, and she translates more than fields. The scene is composite and fictional, with invented figures.

A cooperative of 38 smallholdings sells fruit to a restaurant chain. The chain's purchasing system asks for kilos. The growers send voice messages: "thirty boxes of persimmons today". Edinalva listens, converts, types and rings up when something looks odd. It takes her three hours a day, 66 a month.

The cooperative buys a program that transcribes the audio and converts boxes into kilos. In the first week, it uses 22 kilos a box, which is the weight of a box of **mangoes**. A box of persimmons holds 18. Thirty boxes become 660 kilos on the invoice, and 540 arrive. Murilo, the chain's buyer, writes that the cooperative delivers less than it charges for. Seu Anselmo, who owns the smallholding, says he has never been called a thief.

### What was in her work and wasn't in the request
| What Edinalva did | Does the program do it? |
|---|---|
| Convert boxes into kilos | Yes, if it knows the fruit |
| Notice that "box" has changed its meaning | No: it uses the last value |
| Ask when the number is odd | No: it saves it |
| Tell the grower that the price has fallen, in a way that can be heard | No |
| Bear the irritation of both sides | No, and the irritation is still there |

The first two lines are a translator's, in this lesson's sense. The others are about relationships, and nobody had written them down, not even her.

Suzanne Pawlowski and Daniel Robey interviewed 23 people, IT professionals and users, in a large company. The role of those who stand between areas appears in four practices: gaining permission to cross the boundary, questioning what each side assumes, translating and interpreting, and **giving up ownership** of what they know [@pawlowski2004]. Natalia Levina and Emmanuelle Vaast, with two field studies, add a condition: a shared practice has to be built, in which each side changes its own ways a little to accommodate the other [@levina2005]. We read the abstracts of both. They describe the role, and don't measure what it is worth or how tiring it is.

### The person loses information too
It is tempting to conclude that Edinalva was the perfect translator. She wasn't. In March, Murilo wrote: "if it fails again, we'll change supplier". She told the growers: "they really need it, let's do our best". She wanted to protect people, and she did. She also took away a warning that would have changed the decision to harvest or not in the rain. By the definition at the start of the lesson, it was a **lossy** translation, and those who lost never knew.

She had a reason. Whoever carries bad news receives the first anger, from both sides, every day, with no position to protect her. Softening was the only discount she could give herself.

### What to do with the part that doesn't convert
Dona Odete, who chairs the cooperative, has three routes.

- **Correct the table of weights and carry on without Edinalva.** It costs less. The next new meaning of "box" will be discovered through an accusation.
- **Go back to how it was.** It works, as long as Edinalva doesn't fall ill or take a holiday.
- **Divide it.** The program converts whatever has only one reading: a known fruit, a weight within range. The rest goes to her, with the original audio. And the work gains a name, set hours and the right to carry the whole message.

The third is the one recommended, and it has a price that almost nobody mentions. The gentle cases were the rest in her day. With the program, Edinalva is left with the hard ones only, and three varied hours can become an hour and a half of unbroken conflict. So the agreement includes taking turns with someone else, a direct weekly call between Murilo and two growers, and a review of everything after 60 days with her at the table. The direct call reduces her importance. She was the one who suggested it.

::: exercicio Translate without losing and without wounding
Pass on Murilo's message to the growers: "Third delivery under weight. This shows a lack of respect. If it happens again, we'll change supplier." Up to five sentences.
:::
::: solucao
One version: "The buyer counted three deliveries below the weight on the invoice and is annoyed. He said that if there is another, he will change supplier; take that seriously. I already know that in one of them the error was in our conversion, which used the weight of a mango box for persimmons, and I'll tell him so today. For the other two, I don't know the cause. Can whoever delivered on the 4th and the 9th tell me how many boxes there were, and of which fruit?"

**Marking, from 0 to 5.** The consequence arrives whole, with the same conditions (2). The irritation is reported, and the insult isn't passed on as if it were your own (1). What belongs to your own house appears as such (1). Separates what is known from what is still to be found out, and asks (1). Whoever writes "he asked for more care" loses two points: it came out polite, and it came out false.
:::

**One step up.** A principal distrusts every integration described as "we only type it into the other system", and spends a morning sitting beside the person who types. A director finds, on the payroll, "administrative assistant". For six years, the job title hid from those who decided that the most important contract in the house depended on one person, and it was with that wrong name that the program's savings were worked out.

## The translator written by a language model
It is tempting to ask a language model to discover the correspondences between two formats. Parciak and colleagues tested this in 2024 with nine datasets from the health domain, holding 49 true correspondences in all, with only the names and descriptions of the fields.

The best arrangement showed the newer model every source field for each target field. The average F-measure was 0.58, against 0.34 for a comparison of letters. It found 80% of the correspondences, and nearly half of those it proposed were wrong: an average precision of 0.53 [@parciak2024, p. 6]. Showing one pair at a time did worse than comparing letters, for lack of context. Showing everything at once left the model with no opinion on most pairs [@parciak2024, p. 6-7].

Read this as a quick colleague who is right about half of what they claim. They shorten the search and don't remove the need to check. The models tested are from 2024, and today's should do better; the part that doesn't change is the third layer. `price` and `unit_price` match by name. If one includes tax and the other doesn't, the name won't tell you. Demand that every proposed pair come with a unit and an example, and run the round trip. The person who knows the business signs it off.

# agora
## From format to decision
::: exercicio Three layers
Say in which layer each problem lies: (a) the date `03/04/2026` is 3 April for one source and 4 March for another; (b) one source sends the full name, and the destination wants first name and surname; (c) the file came with a missing quotation mark.
:::
::: solucao
(a) Meaning. The text is read without error under both agreements, and that makes it the most dangerous. When the day is greater than 12, the wrong reading fails and gives the problem away; on other days, it gets through. (b) Structure. Splitting a name in two is an assumption about names that doesn't hold for many people; prefer to ask the source for the fields. (c) Notation. The reader fails at once.
:::

::: exercicio Which closing rule?
Choose between waiting for all, a fixed deadline, the first reply and stopping early if it is good: (a) three copies of the same catalogue answer the same search; (b) two compulsory medical reports; (c) quotes, where any price below 80 will do.
:::
::: solucao
(a) First reply: they all say the same, and the fastest wins. (b) All, with a deadline that **cancels or raises an alert**, and never closes with one report. (c) Deadline with early exit: close at the first one below 80 or at the deadline. These are the strategies Hohpe listed, and each answers a question about the business, not about the network [@hohpe2002, p. 14].
:::

::: exercicio Wait for how many?
Ten sources reply by the deadline with a chance of 0.95 each, independently. What is the chance that all ten arrive? And at least nine? What does that suggest?
:::
::: solucao
All ten: $0.95^{10} \approx 0.599$. Exactly nine: $10 \cdot 0.95^9 \cdot 0.05 \approx 0.315$. At least nine: about 0.914. Giving up one reply takes success from 60% to 91%. If your case accepts "nine out of ten", write that rule into the contract and say who was missing. If the sources slow down together, independence doesn't hold, and the gain will be smaller.
:::

::: exercicio Who goes first?
Today the field `status` accepts `paid` and `pending`. The team wants to add `refunded`. (a) Who should be updated first? (b) And to remove `pending`? (c) The channel keeps messages for 7 days. What changes?
:::
::: solucao
(a) The new set contains the old one. Readers first; once all of them understand `refunded`, the writers may use it. (b) The new set is contained in the old one. Writers first: they stop sending `pending`, and afterwards the readers may stop handling it. (c) In case (b), after the last `pending` is written, wait 7 days before removing the handling from the readers, and add the time of the longest reprocessing you allow. Retention is an old writer that nobody can switch off.
:::

::: exercicio Which law was broken?
A screen shows the name and telephone of a record that also has `created_at`. On saving, the system writes name, telephone and `created_at` with today's date. Which law fails? And if the screen showed the telephone without the country code, and saving discarded it?
:::
::: solucao
In both cases the first law fails: opening and saving without editing changes the original, in the date in one case and in the country code in the other. The second law still holds, and that is why the test "I saved it and it showed correctly" doesn't find the fault. The repair is for the way back to receive the original and preserve what the view doesn't show. A field `updated_at` would be different: changing on every save is the intention, and you decide whether saving without a change counts as an update.
:::

::: exercicio A mean in two levels
Three shops send the regional aggregator their average daily sale and nothing else. The regional one sends the mean of the three to head office. What can head office claim? What should change?
:::
::: solucao
Head office knows the mean of the means, and that is the mean per sale only if all three made the same number of sales. It can't be corrected afterwards, because the number of sales wasn't sent. The mean is algebraic: send sum and count at every level and divide at the end. If head office wants the median, which is holistic, the lower levels must send the values or an approximate summary, with a stated error.
:::

::: exercicio The best deadline
This one would fit in a qualifying examination. An aggregator closes at $t$; the sources reply after an exponential time of mean $a$, and the way back to the screen takes an exponential time of mean $b$, with a total deadline $D$. (a) Show that the best $t$ for $Q(t) = (1 - e^{-t/a})(1 - e^{-(D-t)/b})$ satisfies
$$ \frac{1}{a\,(e^{t/a} - 1)} = \frac{1}{b\,(e^{(D-t)/b} - 1)} $$
(b) Show that the solution is unique. (c) Prove that, if $a = b$, the best is $D/2$.
:::
::: solucao
**(a)** In the interior, $Q > 0$, and maximising $Q$ is the same as maximising $\ln Q$. The derivative of the first term is $\dfrac{e^{-t/a}/a}{1 - e^{-t/a}} = \dfrac{1}{a(e^{t/a}-1)}$. That of the second is $-\dfrac{1}{b(e^{(D-t)/b}-1)}$. Setting the sum to zero gives the condition.

**(b)** The left side decreases in $t$, goes to infinity as $t \to 0$ and is finite at $t = D$. The right side increases in $t$, is finite at $t = 0$ and goes to infinity as $t \to D$. The difference is continuous, strictly decreasing and changes sign. There is exactly one zero. As $Q$ is zero at the ends and positive inside, that zero is the maximum.

**(c)** With $a = b$, $t = D/2$ makes the two sides equal. By uniqueness, it is the best.

With $a = 100$, $b = 300$ and $D = 800$, the condition gives about 273 ms, the value the program found by brute force.
:::

## A small research plan
**Question.** In your system, or in a simulated one, how much does the current deadline cost?

**Data.** For each group, keep for two weeks the time and content of **all** replies, including the late ones. **Method.** Recalculate the result that each deadline from 100 to 3,000 ms would have given and plot two curves: quality of the result and chance of completing. **Measure.** The point at which another 100 ms improves the result by less than a limit chosen before looking at the data. **Threat.** The current deadline may have shaped the behaviour of the sources, which perhaps cancel the work when they notice that nobody is waiting. **Care.** Stored replies contain customer data; agree on retention and access before you start.

# lembrar
## Four questions that fit in a review
1. What does each field mean, and where is that written?
2. Does the combination survive reordering and repetition? If not, where is the identity of the parts?
3. Where does the deadline come from, and what does each millisecond of it cost?
4. What happens to the part that arrives afterwards?

The last is the one most often left unanswered. The Dataflow model names the three ways out for results that change after being published [@akidau2015, p. 1797-1798]. **Discarding**: each publication carries only what arrived since the previous one. **Accumulating**: each publication carries the total so far and replaces the previous one. **Accumulating and retracting**: before the new total goes a message that cancels the old one.

The fault appears when the receiver assumes another mode.

```python rodar
batches = [[90, 87], [79]]

discarding = [sum(batch) for batch in batches]
accumulating, total = [], 0
for batch in batches:
    total += sum(batch)
    accumulating.append(total)
retracting = [accumulating[0], -accumulating[0], accumulating[1]]

for name, output in (
    ("discarding", discarding),
    ("accumulating", accumulating),
    ("retracting", retracting),
):
    print(
        f"{name:<12} publishes {output}: adding them up gives {sum(output)}, keeping the last gives {output[-1]}"
    )
```

The right value is 256. A receiver that **adds** is right with discarding and with retracting, and wrong with accumulating. One that **keeps the last** is right with accumulating and with retracting, and wrong with discarding. The mode is part of the contract, as much as the unit is. The authors report that billing teams had problems precisely for want of an organised way to correct results already sent [@akidau2015, p. 1802]. And if the first result has already become a purchase, no mode solves it: all that is left is to alert someone.

## Completeness: declared, estimated or given up
A source may **declare** that it has finished, as with the marks of Tucker and colleagues [@tucker2003]. The system may **estimate** that it has finished: that is the role of the watermark, an instant $w$ that promises that everything which happened up to $w$ has arrived. Akidau and colleagues separate the perfect mark, which keeps the promise, from the heuristic one, which usually does [@akidau2021, p. 3136]. The estimate errs in both directions: too fast, it leaves late arrivals behind; too slow, a single delayed message holds back the whole result [@akidau2015, p. 1797]. Or someone **gives up** waiting, which is the deadline.

Completeness serves two purposes that get confused: knowing that you can now answer, and knowing that you can now **forget** [@akidau2021, p. 3136-3137]. The second is the deadline of the closed mark, in this lesson's table of events.

```svg alt="Three cards. Declared: the source says it has finished; risk, it crashes before saying so. Estimated: the system works out that it has finished; risk, the estimate is wrong. Given up: the clock decides; risk, losing what was still to come" legenda="Read each row as who decides and what may go wrong. A serious aggregator usually combines the first with the third."
<svg viewBox="0 0 400 250"><rect width="400" height="250" rx="12" fill="#0f1419"/>
<rect x="14" y="16" width="372" height="66" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="30" y="42" font-size="16" fill="#34d399">Declared: the source says "done"</text><text x="30" y="67" font-size="15" fill="#a9b7c6">risk: crashing before saying so</text>
<rect x="14" y="92" width="372" height="66" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="30" y="118" font-size="16" fill="#6aaeff">Estimated: the system works it out</text><text x="30" y="143" font-size="15" fill="#a9b7c6">risk: a wrong estimate</text>
<rect x="14" y="168" width="372" height="66" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="30" y="194" font-size="16" fill="#facc15">Given up: the clock decides</text><text x="30" y="219" font-size="15" fill="#a9b7c6">risk: losing what was still to come</text></svg>
```

Hohpe already listed, in 2002, a partial reply with a deadline as a legitimate strategy [@hohpe2002, p. 14]. What many screens lack is the second half: saying that the result is partial.

## Open problems
::: aberto Checking meaning, not only format
Work on automatic matching assesses whether fields correspond [@rodrigues2013; @parciak2024], and work on compatibility, whether the message can be read [@viotti2022]. Correspondence doesn't guarantee unit, tax included or moment of measurement. **Question:** what share of integration faults lies in each of the three layers? **Data:** fixes in public connector repositories, classified by two people, with the agreement between them published. **Threat:** a fault of meaning that nobody noticed doesn't become a fix, and the count underestimates it. **What would change the conclusion:** if nearly everything lies in notation and structure, validating the schema already solves most of it.
:::

::: aberto Learning the deadline without creating unfairness
Kumar and colleagues learn how long to wait from the times observed [@kumar2015]. **Question:** what happens when the slow source is systematically the smallest company, or the one serving a region with a poorer network? Tuning for the fraction of replies may exclude it every time. **Method:** simulate learned deadlines with sources of different speeds and measure each one's share over time. **Threat:** in real data, size, price and network go together, and separating the effect requires varying the deadline on purpose.
:::

::: aberto Showing the partial result so that someone understands
We know how to work out a partial result. In the searches it made, this lesson found no study of how people who are buying interpret "one carrier is missing". **Question:** which form of notice changes the decision to wait, without alarming? **Method:** alternative screens, with the same information, and a measure of understanding as well as a measure of clicks. **What would change the conclusion:** if no form alters understanding, perhaps the decision should belong to the system, and the notice only to the log.
:::
