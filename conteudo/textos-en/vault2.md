# ideia
## The key comes from three functions, and each fails in its own way
The short part showed `md5(upper(trim(x)))`. It is worth separating what is in there, because nearly every fault in hash keys comes from mixing up the pieces.

::: definicao Calculated key
Let $x_1, \dots, x_n$ be the parts of a business key. The calculated key is $k = h(e(c_1(x_1), \dots, c_n(x_n)))$, where $c_i$ **standardises** each part, $e$ **joins** the parts into one text and $h$ is the **hash** function, which returns a code of fixed length.
:::

Each piece has its own duty.

| Piece | What it must guarantee | Typical failure | Symptom |
|---|---|---|---|
| $c$, standardise | two spellings of the same thing give the same text, and different things don't | space, accent, leading zero | one customer becomes two, or two become one |
| $e$, join | different lists give different texts | gluing without a separator, skipping nulls | two links become one |
| $h$, digest | different texts give different codes, in practice | code too short | chance collision |

::: teorema When the key identifies
If $e$ is injective (it never gives the same text for different lists) and $h$ doesn't collide on the texts the company actually has, then two rows get the same key exactly when their standardised parts are equal.
:::
::: demonstracao
If the standardised parts are equal, $e$ and $h$, being functions, return the same value. In the other direction, equal keys mean that $h$ gave the same code to two texts. Since $h$ doesn't collide on them, the texts are equal. Since $e$ is injective, the lists of parts are equal.
:::

Notice what the theorem does **not** say. It doesn't promise that equal parts describe the same customer. That depends on $c$ and, before it, on the choice of business key. The three duties are different in nature: the one for $h$ is a probability calculation, the one for $e$ is a proof you do once, and the one for $c$ is a business decision that nobody proves. Teams tend to argue about the first, which is the least risky of the three.

```svg alt="Three boxes in sequence: standardise, join and digest. Under each, the nature of the guarantee: business decision, proof and probability" legenda="Read from left to right. The colour changes because the guarantee changes: one is decided, one is proved and one is calculated."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="200" y="28" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">Three pieces, three guarantees</text><rect x="10" y="50" width="116" height="62" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="68.0" y="78.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">standardise</text><text x="68.0" y="99.0" fill="#e6edf3" font-size="15" text-anchor="middle">"cl2 " → CL2</text><text x="68" y="144" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">decided</text><text x="68" y="166" fill="#a9b7c6" font-size="15" text-anchor="middle">with the business</text><path d="M127 81H141" stroke="#a9b7c6" stroke-width="2.5"/><rect x="142" y="50" width="116" height="62" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200.0" y="78.0" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">join</text><text x="200.0" y="99.0" fill="#e6edf3" font-size="15" text-anchor="middle">1, 12 → 1|12</text><text x="200" y="144" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">proved</text><text x="200" y="166" fill="#a9b7c6" font-size="15" text-anchor="middle">once</text><path d="M259 81H273" stroke="#a9b7c6" stroke-width="2.5"/><rect x="274" y="50" width="116" height="62" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="332.0" y="78.0" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">digest</text><text x="332.0" y="99.0" fill="#e6edf3" font-size="15" text-anchor="middle">→ f293...</text><text x="332" y="144" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">calculated</text><text x="332" y="166" fill="#a9b7c6" font-size="15" text-anchor="middle">from the volume</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M10 81H390"/></circle><text x="200" y="204" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">the first is the least certain</text></svg>
```

## What changed between the first and second versions of the method
In the first version of Data Vault, table keys were numbers generated in sequence. Whoever loaded a satellite first had to find the number in the hub. That imposed an order: hubs, then links, then satellites. Giebler and colleagues sum up the change: in version 2.0, with the key calculated from the business key, all the tables can be loaded in parallel [@giebler2019, p. 5].

The trade is clear: the sequence depends on the **state** of the database, and the hash depends only on the **text**. A second system, on another machine, arrives at the same key without asking anything. It is the label at the two stations.

The gain has a price that people seldom mention. Jovanović and colleagues recall what a surrogate key, a number with no meaning, is for: it lets the natural key **change** without dragging the rest of the data along, which they consider of great practical importance when integrating systems [@jovanovic2012, p. 123]. The hash gives that up. If the customer's code changes at the source, the key changes, and the earlier history stays tied to the old key. Both sides are right under different conditions: the sequence protects against a change of code, and the hash protects against dependence between loads.

## PIT and bridge tables add no facts
::: definicao PIT table
Given a hub, satellites $S_1, \dots, S_m$ and a list of dates $D$, the PIT has one row for each key $k$ and each date $d \in D$. In each row, for each satellite $S_j$, it stores $p_j(k, d) = \max\{t : (k, t) \in S_j,\ t \le d\}$, or a marker of absence if there is no version up to $d$.
:::

The definition shows two things. The PIT stores **addresses**, not attributes: the documentation of AutomateDV, a package that generates Data Vault with dbt, speaks of recording each satellite's key and load date so that queries use only equality joins [@autodvpit]. And it is a function of what is already in the satellites. That is why it can be deleted and rebuilt.

A **bridge** does the same with paths. It walks through a hub and several links and stores the keys found on each date. The same documentation notes that it carries no satellite content but may carry ready-made calculations, at the chosen grain [@autodvbridge]. That permission is useful and dangerous, as the part "Break it" shows.

## Neighbours that hash keys get confused with
| Neighbour | Where it comes from | Do two systems reach the same value? | Does it change if the business code changes? |
|---|---|---|---|
| Hash key | the text of the business key | yes, with the same rule | yes |
| Sequence | a counter in the database | no | no |
| Random UUID | a draw | no | no |
| Natural key | the source itself | yes | yes |
| `hashdiff` | the text of the attributes | yes | doesn't identify: it compares versions |
| Stored password | a slow, salted function | it mustn't | a different problem, see [aula:senha] |

The last row but one deserves attention. The **hashdiff** is the hash of a satellite's attributes, used to tell whether anything has changed. It uses the same function as the key for another purpose, and so its risk is worked out differently. That sum is in "Line by line".

# imagine
## The label gets the rule right and hides three problems
Two stations writing the same label without phoning each other make a good picture of a calculated key. The comparison fails in three places.

**You can read a real label; you can't read a hash.** Anyone who sees "RUCKSACK BLUE 12/03" spots a typing error. Anyone who sees `f2931002` spots nothing. That is why the hub also stores the original code: without it, a wrong key can't be investigated.

**The label's rule joins different objects.** Two blue rucksacks lost on the same day get the same label, and the handwriting isn't to blame. Type, colour and date don't identify a rucksack. Databases are the same: if the business key doesn't identify, the hash repeats the mistake perfectly.

**The desk keeps no history.** The label says which object it is. What happened to it each day belongs to the satellites, and finding the right day in several of them is the PIT's work. At the bus company, it would be a sheet pinned to the wall: "on 30 September, the valid card for this object is the one from 15 March".

# preveja
## Intuition gets collisions wrong in both directions
"In a table with billions of rows, will MD5 collide?" People miss high and miss low.

Missing low is the **birthday paradox**. In a group of 23 people, the chance that two share a birthday is already about a half. The reason is that you compare pairs, and 23 people make 253 pairs [@stevens2012, p. 11]. The chance that someone shares **your** birthday is another matter, and far smaller. Preneel, in his 1993 PhD thesis, gives the general rule: with about $\sqrt{n}$ samples from a set of $n$ values, a coincidence becomes likely [@preneel1993, p. 43].

Missing high turns up even in tool documentation. AutomateDV's page on hashing says that, beyond "a few billion" rows, there is a chance of a clash with MD5 [@autodvhash]. There is always a chance. The question is how big, and that can be worked out.

::: teorema Birthday bound
If $n$ different texts receive codes of $b$ bits drawn uniformly and independently, the chance of at least one collision is at most $\dfrac{n(n-1)}{2^{b+1}}$.
:::
::: demonstracao
There are $n(n-1)/2$ pairs. Each pair coincides with chance $2^{-b}$. The chance that at least one of several events happens is, at most, the sum of the chances of each. The sum is $\frac{n(n-1)}{2} \cdot 2^{-b}$.
:::

The program below uses the approximation $1 - e^{-\text{pairs}/2^b}$, which stays good when the chance is no longer small.

```python rodar
from math import expm1


def any_collision(n, bits):
    pairs = n * (n - 1) // 2
    return -expm1(-pairs / 2**bits)


sizes = [32, 64, 128, 256]
print("bits  " + "".join(f"{b:>9}" for b in sizes))
for n in (10**5, 10**9, 5 * 10**9, 10**12):
    odds = [any_collision(n, b) for b in sizes]
    print(f"{n:<6.0e}" + "".join(f"{c:>9.1e}" for c in odds))
```

Read the 128-bit column, which is MD5's. With 5 billion rows, the chance is close to $4 \cdot 10^{-20}$. With a trillion, close to $1.5 \cdot 10^{-15}$. To reach a chance of one in a million you would need about $2.6 \cdot 10^{16}$ keys. The manual's warning is therefore right in principle and misleading in scale.

Now read the 64-bit column. With 5 billion rows, the chance is 49%. This is the real trap: someone cuts the MD5 in half so that the key fits into an integer, and what was negligible turns into the toss of a coin.

::: limite What the sum assumes
The theorem treats the hash as a draw. For ordinary data, that is an accepted working hypothesis. It stops holding when someone **chooses** the texts so that they collide, a case discussed in "Break it".
:::

## Two spellings that look equal to the eye and differ to the hash
Before you run it, predict: in which of these six cases does `upper(trim(x))` give the same key?

```sql rodar
CREATE MACRO hash_key(x) AS md5(upper(trim(x)));
CREATE TABLE cases (kase VARCHAR, a VARCHAR, b VARCHAR);
INSERT INTO cases VALUES
  ('space at the end', 'CL2', ' CL2 '),
  ('tab at the end', 'CL2', 'CL2' || chr(9)),
  ('space in the middle', 'CL 2', 'CL  2'),
  ('leading zero', '2', '002'),
  ('accent in 1 or 2 letters', 'JOSÉ', 'JOSE' || chr(769)),
  ('capitals that matter', 'aB3', 'Ab3');
SELECT kase, hash_key(a) = hash_key(b) AS same_key
FROM cases;
```

Only the first and the last. The first is what we wanted. The last is a **false match**: in a system whose codes tell capitals apart, `aB3` and `Ab3` are two objects, and the rule has merged them.

The middle four are false splits, and each has its own cause:
- DuckDB's `trim` removes spaces, and the tab is still there;
- the space in the middle of the code isn't at either end;
- `2` and `002` are the same number and different texts;
- "É" can be stored as one letter or as "E" followed by an accent, and on screen the two are identical.

The lesson is worth more than the list. The function $c$ doesn't come out of a manual: it comes from **looking at the codes of each source**. A cheap test helps. Count how many distinct codes there are before and after standardising, per source. If the number drops, someone needs to look at the pairs that merged and say whether they really were repeats.

## What people expect of the second run
The prediction in the short part usually comes out right for the hub. For the satellite, many people extend the reasoning: "if running twice changes nothing, rerunning any old batch won't either". That is false, and the next part shows why.

# rodar
## Loading a hub is a union, and so it survives almost anything
Helland calls an operation **idempotent** when a further execution makes no substantive change, and notes that it is up to the application to say what counts as substantive [@helland2007, p. 8 of the PDF]. In the hub, the definition becomes precise.

::: teorema The hub's keys don't depend on order
Let $K(H)$ be the set of keys in the hub and $K(L)$ that of a batch. The load that inserts only what is missing produces $K(H) \cup K(L)$. So loading the same batches in any order, with any repetition, leaves the hub with the same keys.
:::
::: demonstracao
A key is in the hub after the load if it was already there or came in the batch, which is the definition of union. Union is commutative, associative and idempotent ($A \cup A = A$). A sequence of loads gives the union of all the batches, whatever the order or repetition.
:::

The statement is about the **keys** only. The hub's other columns, load date and source, follow another rule: they keep those of the first batch to arrive. If two systems bring customer CL2 on the same day, the recorded source depends on which load finished first. In a project with parallel loads, that column may come out differently in two complete runs. It isn't a fault in the model, but anyone comparing two environments row by row gets a fright. To remove the difference, keep the **smallest** date and, on a tie, the alphabetically smallest source. The minimum is also commutative, associative and idempotent, the same family of operations as in the lesson [aula:crdt].

One caveat: the proof assumes one load at a time. If two sessions check at the same moment that CL2 doesn't exist, both insert it. Protection comes from a uniqueness constraint, from a transaction with enough isolation ([aula:mvcc]) or from one queue per table. Many analytical databases let you declare a primary key and don't check it; find out about yours.

## Loading a satellite depends on order
The satellite inserts a version when it differs from the **last** one stored. Comparing with the last, and not with all of them, is deliberate: if the plan was basic, became full and went back to basic, the return is a fact and needs a row of its own.

But "the last" depends on what came before. A satellite load isn't a union. See what happens when someone reruns an old batch. The program compares two rules: in the first, the row takes the date from the clock; in the second, the batch's own date, and batches older than the last version are ignored.

```python rodar
def load(satellite, batch, day, safe):
    latest = max(satellite, default=("", None))
    if safe and day <= latest[0]:
        return satellite
    if batch == latest[1]:
        return satellite
    return satellite | {(day, batch)}


def run(order, safe):
    satellite = set()
    for batch_day, value, clock in order:
        day = batch_day if safe else clock
        satellite = load(satellite, value, day, safe)
    return sorted(satellite)


monday = ("03-02", "basic")
tuesday = ("03-03", "full")
normal = [(*monday, "03-02"), (*tuesday, "03-03")]
doubled = normal + [(*tuesday, "03-04")]
old = normal + [(*monday, "03-04")]

cases = {"normal": normal, "repeats the latest": doubled, "repeats an old one": old}
for name, order in cases.items():
    print(name)
    print("  date from the clock:", run(order, False))
    print("  date of the batch:  ", run(order, True))
```

Repeating the latest load is harmless under both rules. Repeating Monday's creates a false version under the first rule: the satellite now says that on 4 March the customer went back to the basic plan. No message appears. The operation is idempotent in the strict sense, $f(f(x)) = f(x)$, and is still not safe to reprocess.

```svg alt="Timeline of a customer with basic on 2 March, full on 3 March and a false return to basic on 4 March, caused by repeating the old batch" legenda="The first two points are facts. The third was born of a repeat: the batch of 2 March was read again on the 4th and looked like news."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="200" y="34" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">What the satellite now says</text><text x="320" y="60" fill="#fb8b8b" font-size="15" text-anchor="middle">false version</text><path d="M30 110H380" stroke="#64748b" stroke-width="3"/><circle cx="80" cy="110" r="12" fill="#6aaeff"/><text x="80" y="84" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">basic</text><text x="80" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">2 March</text><circle cx="200" cy="110" r="12" fill="#34d399"/><text x="200" y="84" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">full</text><text x="200" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">3 March</text><circle cx="320" cy="110" r="12" fill="#fb8b8b"/><text x="320" y="84" fill="#fb8b8b" font-size="17" text-anchor="middle" font-weight="700">basic</text><text x="320" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">4 March</text><path d="M312 98l16 24M328 98l-16 24" stroke="#0f1419" stroke-width="3"/><path d="M80 158V182H320V158" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M80 158V182H320V158"/></circle><text x="200" y="208" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">the old batch was read again</text></svg>
```

::: teorema Repeating with the batch's date is safe
Suppose each batch carries its date, the batches were loaded once in increasing order, and the rule inserts only when the batch's date is later than that of the last version **and** the value differs from it. Then repeating any batch already loaded, in any order, doesn't change the satellite.
:::
::: demonstracao
Let $u$ be the date of the last version stored and $d$ that of the repeated batch. If $d \le u$, the rule ignores the batch. If $d > u$, the batch had already been read after the last insertion and produced no row, which happens only when its value equals that of the last version. The rule compares again, finds the same equality and doesn't insert. In both cases the satellite stays the same, and the argument repeats for the next batch.
:::

The theorem has a hypothesis that life breaks: that the batches arrived in order **the first time**. A batch that was never read and arrives late also has $d \le u$, and the rule throws it away in silence. It protects against repetition and loses lateness. Telling the two apart takes a register of batches already read. The lesson [aula:backfill] deals with reprocessing in general; what matters here is that the satellite, on its own, doesn't know the difference.

## Two clocks, and the question each one answers
What should you do with the late batch? It depends on what the date column means. Snodgrass separates two times: **valid time**, when the fact held in the world, and **transaction time**, when the database recorded it. A transaction-time table only ever receives additions, because you can't change what was stored yesterday [@snodgrass2000, p. 249].

The vault's load date is transaction time. So the late batch of 2 March, read on the 4th, should go in with load date 4 and with a second column saying it held from the 2nd. AutomateDV's documentation describes that second column, `EFFECTIVE_FROM`. It says that the two together let you ask "what did we know when" and "what happened when", and warns that the second column isn't part of the Data Vault 2.0 standard [@autodvsat].

| Question | Column that filters |
|---|---|
| What did the database know on 3 March? | load date |
| What held on 3 March, given everything known today? | effective date |
| What did the database believe, on 3 March, had held on 2 March? | both |

The program's safe rule used the batch's date as if it were the load date. That is acceptable when batches arrive on the day and in order. When they don't, you need both columns and a written decision about which one orders the versions.

## How much work the PIT saves
Without a PIT, a query combining two satellites joins every version of one with every version of the other and then throws most away. The program measures this in a small setting: a thousand customers, 36 versions in the first satellite, 12 in the second, and a hundred customers with no row in the second.

```python rodar
import duckdb

b = duckdb.connect()
b.execute("""
CREATE TABLE hub AS SELECT range AS hk FROM range(1000);
CREATE TABLE sat_a AS SELECT hk, range * 10 AS loaded, range AS a
  FROM hub, range(36);
CREATE TABLE sat_b AS SELECT hk, range * 30 AS loaded, range AS b
  FROM hub, range(12) WHERE hk < 900;
CREATE TABLE pit AS
SELECT h.hk,
  (SELECT max(loaded) FROM sat_a AS s
   WHERE s.hk = h.hk AND loaded <= 200) AS a_on,
  (SELECT max(loaded) FROM sat_b AS s
   WHERE s.hk = h.hk AND loaded <= 200) AS b_on
FROM hub AS h
""")


def count(text):
    query = "SELECT count(*) FROM " + text
    return b.execute(query).fetchone()[0]


print("pairs on the key alone:", count("sat_a JOIN sat_b USING (hk)"))
print(
    "after the date cut:",
    count("sat_a AS x JOIN sat_b AS y USING (hk) WHERE x.loaded <= 200 AND y.loaded <= 200"),
)
EQUAL = """pit AS p
{0} JOIN sat_a AS x ON x.hk = p.hk AND x.loaded = p.a_on
{0} JOIN sat_b AS y ON y.hk = p.hk AND y.loaded = p.b_on"""
print("through the PIT, JOIN:", count(EQUAL.format("")))
print("through the PIT, LEFT JOIN:", count(EQUAL.format("LEFT")))
```

With $v_1$ and $v_2$ versions per customer, joining on the key alone produces $v_1 \cdot v_2$ pairs for each. Here that is $36 \cdot 12 = 432$ pairs for each of the 900 customers present in both, which makes 388,800. Filtering by date first helps: $21 \cdot 7 = 147$ pairs per customer remain, or 132,300. The PIT gets to a thousand rows, which is the answer. With $m$ satellites, the product has $m$ factors, and the PIT still has one row per customer and date.

These are row counts, not times. A database can avoid part of that product with window functions ([aula:janela]) or with an operator of its own, the subject of the next part. The count shows why the method invented the PIT, not how much your query will gain.

The last two lines of the output tell another story. With a plain `JOIN`, a hundred customers vanished: those with no version in the second satellite. This is the most common mistake when building a first PIT, and it gives no message. There are two ways out: use a `LEFT JOIN`, or insert into each satellite an artificial row, very old and with empty attributes, so that every key always finds a partner. The second keeps the equality join and asks you never to count that row as data.

# linhas
## Joining the parts without ambiguity has an exact solution
The short part swapped `||` for `concat_ws('|', ...)`. The swap fixes the case of `1` and `12`. It doesn't make the joining injective. The program compares three ways to join: glue with a separator and skip nulls, as `concat_ws` does; use a marker for the null, as AutomateDV does, writing `^^` in its place and `||` between the parts [@autodvhash]; and write the length of each part before it.

```python rodar
def glue(parts):
    return "|".join(p for p in parts if p is not None)


def mark(parts):
    return "||".join("^^" if p in (None, "") else p for p in parts)


def measure(parts):
    return "".join("-;" if p is None else f"{len(p)}:{p};" for p in parts)


pairs = {
    "null changes place": (("A", None, "B"), ("A", "B", None)),
    "separator in code": (("A|", "B"), ("A", "|B")),
    "null and empty": (("A", None), ("A", "")),
    "marker in code": (("A", None), ("A", "^^")),
}
print(f"{'pair of keys':<20} glue   mark   measure")
for name, (x, y) in pairs.items():
    merged = [f(x) == f(y) for f in (glue, mark, measure)]
    words = ["same  " if j else "differ" for j in merged]
    print(f"{name:<20}", *words)
```

The first fails in two cases. The second fixes the null that changes place, the most frequent in practice, and treats null and empty as equal on purpose, because text files tend to confuse the two. It still goes wrong when the code itself contains the separator or the marker. The third makes no mistake in any of them.

::: teorema Length before text is injective
Write each part $p$ as `length:p;` and the null as `-;`. Different lists of parts give different texts.
:::
::: demonstracao
We show that the list can be recovered from the text, from left to right. If the text has ended, the list has ended. If the next character is `-`, the part is null, and the piece is exactly two characters long. Otherwise there is a number up to the first `:`, and that number has only digits, so the `:` is found without doubt. The number says how many characters to read, whatever they are, separators included. Then comes the `;`, and the reading starts again. At no point are there two options. If two lists gave the same text, the reading would return both, and it returns only one.
:::

The idea isn't new. The standard NIST SP 800-185 defines a function, TupleHash, made to digest a **list** of texts. The example it gives is the fault in our short part: the list (`abc`, `d`) must give a different code from the list (`ab`, `cd`), although they are equal once glued [@nist800185, p. 12]. The standard's solution also encodes the length of each part.

Is it worth switching everything to that form? It depends on the codes. If all the parts are numbers or abbreviations whose format is checked on entry, separator and marker will do, and the SQL stays readable. If any part is free text, typed by someone outside, the doubt is no longer theoretical. What doesn't work is deciding without looking.

## The hashdiff has a risk sum of its own
In the key, a collision between **any** two rows of the table does harm, which is why the number of pairs matters. In the hashdiff, you compare only two consecutive versions of the same customer. If they collide, the satellite fails to record one change. With $m$ comparisons made over the system's life, the chance of losing at least one is at most $m \cdot 2^{-b}$, with no square. A trillion comparisons at 128 bits gives less than $3 \cdot 10^{-27}$. The hashdiff's collision risk is therefore much smaller than the key's.

The hashdiff's danger is a different one, and it always turns up: it changes when **the recipe** changes, even if the data doesn't.

```python rodar
from hashlib import md5


def digest(row, columns):
    text = "||".join(str(row.get(c) or "^^") for c in columns)
    return md5(text.encode()).hexdigest()


def new_versions(stored, arrived, columns):
    return sum(digest(arrived[k], columns) != old for k, old in stored.items())


def prepare(columns):
    customers = {f"CL{i}": {"plan": "full", "city": "Leeds"} for i in range(1000)}
    return ({k: digest(v, columns) for k, v in customers.items()}, customers)


before = ["plan", "city"]
stored, today = prepare(before)
today["CL7"]["plan"] = "basic"

print("ordinary day:", new_versions(stored, today, before))
print("with the channel column, still empty:", new_versions(stored, today, before + ["channel"]))
print("with the columns in another order:", new_versions(stored, today, before[::-1]))
```

On an ordinary day, a thousand customers and one change produce one new version. When the team adds a column, still empty, every hashdiff changes, and the satellite gains a thousand false versions. Changing the order of the columns does the same. An audit that counts changes per day will see a peak that never happened.

There are three defences. Fix the order of the columns, which AutomateDV does alphabetically [@autodvhash]. Put a new attribute into a **new satellite**, which is the model's way of growing by addition. And, if the recipe must change, recalculate the hashdiff of the last stored version with the new recipe before the next load, rather than let the load discover the difference.

Is the hashdiff necessary? No. Comparing the columns one by one, with `IS DISTINCT FROM` for nulls ([aula:null]), gives the same answer, with no possible collision. The hashdiff trades that for a short expression, the same in every satellite, and that is the reason the documentation states [@autodvhash]. It is a choice in favour of a standard pattern, not a logical requirement.

## You pay for the key's length in every table
An MD5 takes 16 bytes in binary form and 32 characters in hexadecimal. A big integer takes 8 bytes. It sounds like little, until you count how many times the key is repeated.

Consider a link between three hubs with 100 million rows. It stores its own key and those of the three hubs: four keys per row.

| Format | Bytes per key | Four keys, 100 million rows |
|---|---|---|
| 64-bit integer | 8 | 3.2 GB |
| binary MD5 | 16 | 6.4 GB |
| hexadecimal MD5 | 32 | 12.8 GB |
| binary SHA-256 | 32 | 12.8 GB |
| hexadecimal SHA-256 | 64 | 25.6 GB |

These are sizes before compression, in decimal gigabytes. And compression helps little: hash codes look like random draws, with no repetition or order to exploit. A sequential integer is the opposite case. So, in a column store ([aula:colunar]), the difference on disk tends to be larger than the one in the table, not smaller. That last sentence is this lesson's inference: measure it on your data.

The practical conclusion is direct: use the binary type. Going from hexadecimal to binary halves the key without losing a bit. Going from MD5 to SHA-256 doubles it and, by the birthday sum, is justified only by a policy requirement or by an adversary, not by volume.

And join speed? We looked for a peer-reviewed study comparing hash and sequence keys in the same vault, and **found none in this search**. There are tests published by vendors, which we don't use as evidence. Schiller's dissertation, which set out to compare the vault with the star, suggests that a hash's fixed length may speed up comparisons at large volumes, but attributes the claim to the method's book and doesn't test it [@schiller2016, p. 62].

## A database operator can replace the PIT
The query a PIT answers ("the last version up to the date") has a name in some databases: an **as of** join. DuckDB has `ASOF JOIN`, which returns, for each row on the left, at most one on the right, the nearest in time [@duckasof]. The DuckDB team explains the gain: with `lead()` and an inequality, the optimiser doesn't know that the periods don't overlap; with its own operator, it sorts one side and stops at the first match found [@duckasofblog].

```sql rodar
CREATE TABLE profile
  (hk VARCHAR, loaded_on DATE, segment VARCHAR);
INSERT INTO profile VALUES
  ('h2', '2026-03-01', 'basic'), ('h2', '2026-03-15', 'full');
CREATE TABLE scores (hk VARCHAR, loaded_on DATE, score INTEGER);
INSERT INTO scores VALUES
  ('h2', '2026-09-01', 7), ('h2', '2026-10-02', 9);
CREATE TABLE request (hk VARCHAR, day DATE);
INSERT INTO request VALUES
  ('h2', '2026-03-10'), ('h2', '2026-09-30'), ('h2', '2026-10-31');

SELECT p.day, c.segment, n.score
FROM request AS p
ASOF LEFT JOIN profile AS c
  ON c.hk = p.hk AND p.day >= c.loaded_on
ASOF LEFT JOIN scores AS n
  ON n.hk = p.hk AND p.day >= n.loaded_on
ORDER BY p.day;
```

The result matches that of the PIT in the short part, with no helper table. So when does a PIT still pay for itself?

| Situation | PIT | `ASOF JOIN` |
|---|---|---|
| Many queries on the same closing date | works it out once | works it out on every query |
| Arbitrary dates, chosen on the spot | not covered | covered |
| Database without the operator | works in any | unavailable |
| Proof of what a report used | stores the addresses | only if the satellite hasn't changed |
| Maintenance | one more load to watch | none |

The fourth row is often forgotten. The PIT of a closing date records **which versions** went into the number. It is a small piece of proof, useful even when speed doesn't matter.

## A PIT ages badly only when the past changes
For a date $d$ already gone, the PIT row is $\max\{t \le d\}$. If no satellite receives versions with a load date at or before $d$, the maximum doesn't change, and the PIT for that date is right for ever. This is the transaction-time property Snodgrass describes: a query on a past state returns the same result at any moment in the future [@snodgrass2000, p. 249].

The reverse also holds. If the team stores late batches with the old date, the old PIT becomes wrong in silence. The two rules must be decided together: **either** the load date is always the clock's, and past PITs never change, **or** late batches go in with an old date, and every PIT from that date on must be rebuilt.

That leaves size. A daily PIT for a million customers creates a million rows a day: 365 million in the first year, and 1.825 billion in five. A retention policy changes the scale. Keeping 90 daily dates, 24 month ends and 10 year ends makes 124 dates, or 124 million rows, and they stop growing. Whoever needs a date outside the list pays for the slow query that day.

## A bridge multiplies rows, and the sum has to know it
A bridge stores paths already walked. If a path crosses two many-to-many relationships, the same card appears several times.

```sql rodar
CREATE TABLE customer_account (customer VARCHAR, account VARCHAR);
INSERT INTO customer_account VALUES
  ('Ana', 'K1'), ('Rui', 'K1'), ('Rui', 'K2');
CREATE TABLE account_card
  (account VARCHAR, card VARCHAR, credit_limit INTEGER);
INSERT INTO account_card VALUES
  ('K1', 'T1', 500), ('K1', 'T2', 300), ('K2', 'T3', 200);

CREATE TABLE bridge AS
SELECT DATE '2026-09-30' AS day,
       a.customer, a.account, b.card, b.credit_limit
FROM customer_account AS a
JOIN account_card AS b USING (account);

SELECT customer, sum(credit_limit) AS credit_limit FROM bridge
GROUP BY customer ORDER BY customer;
SELECT sum(credit_limit) AS adding_the_bridge,
       (SELECT sum(credit_limit) FROM account_card) AS real_limit
FROM bridge;
```

Ana and Rui share account K1. Each person's limit is right: 800 for her and 1,000 for him. Adding up the bridge gives 1,800, and the limit the bank granted is 1,000. Cards T1 and T2 were counted once per holder. It is the fault from the lesson [aula:joindup], now inside a ready-made table, which looks more trustworthy than a query.

The way out is to state the bridge's grain in one sentence ("one row per person, account and card") and to store in it only measures that hold at that grain ([aula:grao]). If you need to add up by account, build another bridge or a share column with a written rule.

And does it speed things up? There is one measurement. Schiller extended a small vault with country and region, which increased the joins, and then created a bridge between region, country and supplier. Over the eight queries affected, total time fell by 18%. The gain per query ranged from 2% to 36% [@schiller2016, p. 90].

| Query | Extended vault | With bridge | Reduction |
|---|---|---|---|
| Q3.1 | 84.3 s | 53.7 s | 36% |
| Q4.2 | 174.0 s | 134.5 s | 23% |
| Q4.1 | 141.0 s | 121.3 s | 14% |
| Q3.2 | 55.7 s | 54.7 s | 2% |

The reductions are this lesson's sums on the published times. The limits are large: one laptop with 4 GB of memory, a single data volume, SQL Server 2014 and one run per query, with no measure of variation. The PIT wasn't tested, because no hub in that model had more than one satellite [@schiller2016, p. 67]. The author recommends bridges only when the performance problem is serious, since they take up space and complicate the model [@schiller2016, p. 70].

# quebre
## One null in the hub freezes the load for ever
The query in the short part uses `NOT IN`. It has a fault that doesn't show with the example's data. Suppose that, on the first day, a row arrives without a code.

```sql rodar
CREATE TABLE hub (hk VARCHAR);
CREATE TABLE day1 (code VARCHAR);
INSERT INTO day1 VALUES ('CL2'), (NULL);
CREATE TABLE day2 (code VARCHAR);
INSERT INTO day2 VALUES ('CL7'), ('CL8');

INSERT INTO hub SELECT md5(code) FROM day1
WHERE md5(code) NOT IN (SELECT hk FROM hub);
INSERT INTO hub SELECT md5(code) FROM day2
WHERE md5(code) NOT IN (SELECT hk FROM hub);
SELECT 'NOT IN' AS mode, count(*) AS row_count, count(hk) AS keys
FROM hub;

DELETE FROM hub;
INSERT INTO hub SELECT md5(d.code) FROM day1 AS d
WHERE d.code IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM hub AS h
                  WHERE h.hk = md5(d.code));
INSERT INTO hub SELECT md5(d.code) FROM day2 AS d
WHERE d.code IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM hub AS h
                  WHERE h.hk = md5(d.code));
SELECT 'NOT EXISTS' AS mode, count(*) AS row_count,
       count(hk) AS keys
FROM hub;
```

With `NOT IN`, the hub ends with 2 rows and 1 key: CL2 and a null went in. On the second day, CL7 and CL8 didn't. No error, no warning, and the same will happen every day from then on.

The cause is in the lesson [aula:null]. With the hub empty, `NOT IN` an empty list is true even for the null, and in it goes. From then on, comparing any new key with a list that contains a null gives "unknown", and the `WHERE` discards the row. `NOT EXISTS`, with nulls filtered out first, fixes it. A `NOT NULL` constraint on the key column would have shown the problem on day one.

This is the reason to test the second load with **new data**, and not only with the repeat. The repeat would pass the test.

## The hash doesn't mend a bad business key
The field study by Giebler and colleagues followed the use of Data Vault at a large manufacturer, whose production area had more than 600 source systems. The first serious problem was this: the **same code** stood for different objects in different systems [@giebler2019, p. 6]. The hash, faithful to the text, united parts that had nothing to do with each other.

The method's reference suggests putting the source system inside the key or creating one hub per system. The authors point out the cost of each: the first stops integrating the sources; the second multiplies tables. The team ended up keeping one hub with a satellite per source and requiring the query to give both code **and** system [@giebler2019, p. 6-7]. Notice what that means: in that hub, a row isn't an object. It is a code, which may belong to several.

| Fault in the business key | What the hash does | What fixes it |
|---|---|---|
| Same code, different objects | joins the two | source in the key, or a hub per domain of codes |
| Same object, different codes | splits it in two | an equivalence link between the two keys |
| Code reused years later | joins the old and the new | include the period or issue in the key |
| Code corrected at the source | creates another object | an equivalence link, with a date |

None of these solutions is technical at heart. All of them need someone from the business to say what identifies what. Among the eight professionals interviewed by Vines and Tanasescu, the difficulty of finding the business key appears among the challenges reported, and it was taken to the business areas to be settled [@vines2024, p. 3602].

## The hash of a personal document number comes undone in seconds
The short part warned that the hash of a tax number isn't anonymous. How much does it cost to undo one? Marx and colleagues measured, with an ordinary graphics card, 6.021 billion MD5s a second and 0.844 billion SHA-256s [@marx2018, p. 59]. A CPF, the Brazilian taxpayer number, has eleven digits, but the last two are calculated from the first nine. That leaves a billion possibilities.

```python rodar
from hashlib import md5
from hmac import new as hmac


def search(target, digest):
    for n in range(1_000_000):
        code = f"{n:06d}"
        if digest(code) == target:
            return code
    return None


def plain(code):
    return md5(code.encode()).hexdigest()


def with_secret(code, secret=b"kept outside the database"):
    return hmac(secret, code.encode(), "sha256").hexdigest()


print("md5 of the staff number:", search(plain("480217"), plain))
print("hmac, without the secret:", search(with_secret("480217"), plain))
print("hashes per second on the study's card:", 6_021_000_000)
print("seconds for a billion numbers:", round(10**9 / 6.021e9, 2))
```

A billion divided by 6.021 billion a second gives 0.17 seconds for every possible CPF. With SHA-256, 1.2 seconds. The code's length doesn't protect, because the attack doesn't break the function: it walks through the **inputs**, and there are few of them. In the study, a million German telephone numbers were recovered completely in under three hours, with either function [@marx2018, p. 62].

The program uses a six-digit staff number so as to fit into a second. With the plain hash, the search finds the number. With **HMAC**, which mixes a secret into the calculation, anyone without the secret finds nothing. The European Data Protection Board describes the same principle: the secret needs enough unpredictability to withstand a brute-force attempt [@edpb2025, p. 21]. The text cited is the public consultation version, from January 2025.

In Brazilian law, the distinction has effects. Anonymised data falls outside the LGPD, the data protection act, only while the process can't be reversed with reasonable effort (article 12), and pseudonymisation assumes that the additional information is kept apart, in a controlled environment (article 13, paragraph 4) [@lgpd]. An MD5 of a CPF without a secret doesn't meet the first definition, and the second is hard to sustain, since the "additional information" is the list of all CPFs, which anyone can generate. This reading is the lesson's; your legal team decides.

The secret has a price in the vault. It must be **the same** in every load, for ever, or the keys stop matching. AutomateDV's documentation advises keeping it outside the database [@autodvhash]. Losing it means losing the ability to load. Changing it means recalculating everything.

## Changing the function is a migration
A team decides to move from MD5 to SHA-256. Every key changes: those of the hubs, those the links repeat, those of each satellite, PIT and bridge. AutomateDV's documentation warns that the change calls for a complete reload, and recommends it only to those who still have the source data [@autodvhash].

There is a middle way, as long as the hub stores the original code. It lets you calculate the new key next to the old one and switch the other tables by joining, one at a time. It is one more reason never to delete the business key from the hub.

## When the key changes, the rule only one person knew disappears
There is another migration with the same shape: leaving the sequence of the method's first version and moving to the hash. It also touches whoever has looked after the loads until now. The scene is composite and fictional, and the numbers are made up.

A container terminal has loaded its vault by sequence for nine years. Dalva built those loads and answers when they stop. There are three stages in a queue: hubs in 1h20, links in 1h50 and satellites in 2h. The queue takes 5h10, and port operations need the data at 6 am. Caíque arrived in March and proposes the hash. With no lookup in the hub, the three stages run together, and the night falls to about 2h.

In the meeting, Dalva says: "this will go wrong". Ruth, the manager, asks why. Dalva answers that she knows those loads. Caíque writes down "resistance".

Both are right, each about one part. Caíque's sum is good. And Dalva knows something she hasn't said, because to her it goes without saying: before looking up the number in the hub, her load checks a list of 312 pairs of codes that are **the same container**. With the hash, each system works out the key alone, and the list has nowhere to live. On the first night, 312 containers would become 624.

There is also what nobody has put on the table. Caíque was hired to shorten the night and has three months to show results. Dalva took years to master all this, and the proposal seems to say it was worth nothing. She is also tired of being the only one the phone wakes. Ruth has promised a date.

### What is known about people who master a method
Bilalić, McLeod and Gobet gave chess players a position with two ways out: a very well-known one and a shorter, less familiar one. The task was to find the shorter. All six grandmasters did. Among the 11 masters, two did. Among the 11 candidate masters, none. When the well-known way out was removed from the board, every one of them found the short one [@bilalic2008, p. 16 to 18 of the manuscript].

Two details correct the hasty reading. Those who failed searched for as long as those who succeeded, and the authors conclude that the cause **is not a lack of will** [@bilalic2008, p. 18, 32 of the manuscript]. And those who knew more were less trapped, not more. "Experts resist the new" comes out of this study badly. It has clear limits: it is chess, in seconds, with nobody's job at stake. Carrying it over to a data team is this lesson's inference.

It suggests a better question than "why are you against it?". Take the familiar solution off the board: "if the lookup in the hub stopped existing tomorrow, what does it do today that nobody would be doing?". Dalva answers within a minute: the list. The same question works for Caíque, who has a familiar way out of his own, the hash.

### Three paths, and the price of each
| Path | Gains | Loses |
|---|---|---|
| Switch everything in one weekend | Ruth's date | the 312 pairs, and the trust of whoever finds the error |
| Leave it as it is | no surprises | the night stays at its limit, and the secret stays with one person |
| Run both loads for six weeks and compare every day | the differences show up before the switch | six weeks of double machine time, and the date |

They choose the third, and Dalva's list becomes part of the design. In 222 pairs, someone typed the letter O instead of a zero. That is solved when standardising, only in the last seven characters, because the start of the code is made of letters. In the other 90, the container was registered again under another code. No function can discover that: they become an equivalence link, with a date.

The largest price is Dalva's, and she should be told so plainly. Writing the rule down takes away her exclusivity. What she receives in return has to be on the same sheet: authorship of the rule, an on-call rota shared by three, and paid time to learn the new method. If all she gets is "thank you for your help", her silence at the next meeting will have been taught.

::: exercicio Write before the meeting
You are going to propose replacing a process that a colleague has maintained for years. Write the message you send her **before** presenting the idea to the group, in up to six sentences.
:::
::: solucao
One version: "Hi, Dalva. I want to propose that the load use hash keys, because the night is finishing at 5.40 and the port opens at 6. Before I take it to the group, I need to know what your load solves that I am not seeing. If the lookup in the hub stopped existing, what would nobody be doing? I can sit with you on Thursday, and whatever comes out of it goes into the design under your name. If a reason not to switch turns up, I will take that reason to Ruth."

**Marking, from 0 to 5.** States the problem with a number, without blaming the current process (1). Asks a question that only she can answer (2). Says what happens to the answer, even if it brings the idea down (1). Doesn't flatter as a tactic or hide that the proposal already exists (1). If the switch has already been decided above you, "I will take that reason" has to be true; if it isn't, say what is still open.
:::

**One step up.** A principal reads "this will go wrong" as a requirement nobody has worded yet, and keeps asking until it becomes a line that can be tested. A director sees something else: for nine years, the company accepted that 312 business decisions lived in one person's head. Caíque's proposal only made that visible.

## When someone wants there to be a collision
The birthday sum assumes chance. For MD5, there are methods that build collisions on purpose: RFC 6151 cites an attack taking about a minute on a laptop of the time and concludes that the function won't do where collision resistance is required [@rfc6151]. Stevens's thesis develops the stronger version, in which the two texts begin however the attacker likes [@stevens2012, p. 43-50]. It even mentions systems that use the hash of the content as its address, a close relative of a vault's key [@stevens2012, p. 47].

Does that matter to a vault? Only if someone outside can choose a long, free-form business key, and if they gain from the merging of two entities. The blocks these attacks need to insert are random-looking binary data, which won't pass for a validated nine-digit code. An open text field, used as a key in an anti-fraud process, does deserve SHA-256. The same RFC accepts MD5 for detecting unintended errors [@rfc6151], and that is its common use in a vault.

# agora
## Exercises from basic to qualifying level
::: exercicio Which of the three pieces failed?
For each case, say whether the fault lies in standardising, joining or digesting. (a) `CL2` and `cl2` became two customers. (b) Contract `1` of customer `12` and contract `11` of customer `2` have the same key. (c) The team kept only the first 8 characters of the MD5 and, with 100 thousand customers, found two equal keys.
:::
::: solucao
(a) Standardising: `upper` was missing. (b) Joining: gluing without a separator gave `112` for both. (c) Digesting: 8 hexadecimal characters are 32 bits, and the table in the "Predict" part gives a 69% chance of some collision with 100 thousand keys.
:::

::: exercicio The sum for your table
A hub will have 200 million keys. Work out the bound on the chance of collision with the whole MD5 and with 64 bits. Would you accept the 64-bit version?
:::
::: solucao
The bound is $n^2 / 2^{b+1}$, with $n^2 = 4 \cdot 10^{16}$. With 128 bits: $4 \cdot 10^{16} / 6.8 \cdot 10^{38}$, about $6 \cdot 10^{-23}$. With 64 bits: $4 \cdot 10^{16} / 3.7 \cdot 10^{19}$, about $0.001$, or one chance in a thousand. One in a thousand, for merging two customers without warning, in a table that is still going to grow, is a lot. If the 64-bit key is compulsory, the load has to check: every time a key already exists in the hub, compare the original code, and stop if it differs. With the check, the collision is no longer silent.
:::

::: exercicio A PIT that loses no customers
Customer `h1` has no score, and on 10 March customer `h2` didn't yet have a plan. Build a PIT for 10 March and 30 September that lets you use a plain `JOIN` and returns four rows.
:::
::: solucao
Insert into each satellite an artificial row, with a very old date and null attributes, for every key in the hub. That way every `max` finds something.

```sql rodar
CREATE TABLE hub (hk VARCHAR);
INSERT INTO hub VALUES ('h1'), ('h2');
CREATE TABLE sat_plan (hk VARCHAR, loaded_on DATE, plan VARCHAR);
INSERT INTO sat_plan VALUES
  ('h1', '2026-03-01', 'basic'), ('h2', '2026-03-15', 'full');
CREATE TABLE sat_score (hk VARCHAR, loaded_on DATE, score INTEGER);
INSERT INTO sat_score VALUES ('h2', '2026-09-01', 7);

INSERT INTO sat_plan SELECT hk, DATE '1900-01-01', NULL FROM hub;
INSERT INTO sat_score SELECT hk, DATE '1900-01-01', NULL FROM hub;

CREATE TABLE pit AS
SELECT h.hk, d.day,
  (SELECT max(loaded_on) FROM sat_plan AS s
   WHERE s.hk = h.hk AND s.loaded_on <= d.day) AS plan_on,
  (SELECT max(loaded_on) FROM sat_score AS s
   WHERE s.hk = h.hk AND s.loaded_on <= d.day) AS score_on
FROM hub AS h
CROSS JOIN (VALUES (DATE '2026-03-10'), (DATE '2026-09-30')) AS d(day);

SELECT p.day, p.hk, x.plan, y.score
FROM pit AS p
JOIN sat_plan AS x ON x.hk = p.hk AND x.loaded_on = p.plan_on
JOIN sat_score AS y ON y.hk = p.hk AND y.loaded_on = p.score_on
ORDER BY p.day, p.hk;
```

There are four rows, with a null where there was no information. The 1900 row is a convention: document it, and leave it out of any count of versions.
:::

::: exercicio How much room the PIT takes
A hub has 4 million customers and three satellites. The PIT stores the key in 16 bytes and the dates in 4 bytes each, one for the snapshot and one per satellite. With the retention of 124 dates from the "Line by line" part, how many rows and how many gigabytes does it have, uncompressed?
:::
::: solucao
That is $4 \cdot 10^6 \cdot 124 = 496$ million rows. Each has $16 + 4 + 3 \cdot 4 = 32$ bytes. The total is 15.9 GB. Without retention, five years of daily dates would give 7.3 billion rows and 234 GB, fifteen times as much, for dates that hardly anyone queries.
:::

::: exercicio Comparing with every version
A colleague suggests inserting into the satellite only when the hashdiff doesn't appear in **any** version of the customer. He says this way repeating an old batch no longer creates a false version. Is he right? What is lost?
:::
::: solucao
He is right about the repeat: the old batch's value is already stored, and nothing goes in. But the sequence basic, full, basic is also a real change. Under his rule, the return to basic is never recorded, and the satellite answers "full" for ever. The rule trades a mistake that depends on a repeat for another that happens every time an attribute goes back to an old value, which is common for contract status, address and price.
:::

::: exercicio The batch that arrived late
The batch of 2 March was never read and turns up on the 5th, after those of the 3rd and 4th. The satellite has a load date and an effective date. Which row do you insert? What do the questions "what did we know on 3 March?" and "what held on 2 March?" answer? And the PITs of 3 and 4 March?
:::
::: solucao
Insert a row with load date 5 March and effective date 2 March. For "what did we know on 3 March", filter the load date up to the 3rd: the new row doesn't appear, and that is right, because on that day nobody knew. For "what held on 2 March, according to what is known today", order by effective date: the row appears. The PITs of 3 and 4 March, built on load date, remain correct and mustn't be rebuilt. If there is a PIT by effective date, that one does need rebuilding from 2 March on.
:::

::: exercicio A satellite load that doesn't depend on order
Prove that the rule "insert if the value differs from the last version stored" can't always give the same result for any order of delivery. Then propose a way of storing the data in which order and repetition don't matter, prove that it works and say what it costs.
:::
::: solucao
**It can't.** Take the batches $(1, A)$ and $(2, B)$, with $A \ne B$. In the order 1, 2, the satellite ends with $A$ and then $B$. In the order 2, 1, it ends with $B$ and then $A$: the last row stored is a different one. Two results for the same set of batches.

**A form that works.** Store each **observation**, that is, the triple (key, batch date, value), in a set, without comparing it with anything. The load is a union and, by the hub's theorem, depends on neither order nor repetition. The versions become a query: order the observations by date and keep those that differ from the previous one. Since the query is a function of the set, and the set is the same, the result is the same.

```python rodar
from itertools import permutations


def by_latest(batches):
    satellite = []
    for day, value in batches:
        if not satellite or satellite[-1][1] != value:
            satellite.append((day, value))
    return tuple(satellite)


def by_observations(batches):
    seen = set(batches)
    versions, previous = [], None
    for day, value in sorted(seen):
        if value != previous:
            versions.append((day, value))
        previous = value
    return tuple(versions)


batches = [(1, "basic"), (2, "full"), (3, "full"), (4, "basic")]
deliveries = [p + (p[0],) for p in permutations(batches)]
print("deliveries tested:", len(deliveries))
print("results by the latest:", len({by_latest(e) for e in deliveries}))
print("results by observations:", len({by_observations(e) for e in deliveries}))
print(by_observations(deliveries[0]))
```

The 24 orders of the four batches, each with its first repeated at the end, give 24 different satellites under the latest-version rule and a single one from the observations.

**The cost.** The set stores one row per key and per batch, even when nothing changes. With a million customers and one batch a day, that is 365 million rows a year, against perhaps a few million versions. It is the price of making reprocessing trivial. A middle way used in practice is to keep the received files unchanged and rebuild the satellite from them when in doubt, which is the same idea with the observations in another place. Note one hypothesis: there is a single value per key and date. With two values in the same batch, the ordering needs a declared tie-break.
:::

## An experiment that is missing, and fits into a month
The question: **in a column store, how much does a hash key cost compared with a sequence, in loading and in querying?** We found no peer-reviewed study that answers it, and Schiller's dissertation left as future work repeating the measurements at larger volumes and testing the PIT [@schiller2016, p. 73].

1. Generate the TPC-H data at three scales, for example 1, 10 and 30, with a fixed seed.
2. Build the same vault with four keys: 64-bit sequence, binary MD5, hexadecimal MD5 and binary SHA-256.
3. Measure bytes per table after compression, load time for the hub, the link and the satellite, and the time of five queries with and without a PIT.
4. Repeat each measurement at least ten times, in random order, with a cleared cache, and publish all the times, not only the mean.
5. Before measuring, write down what you expect and what difference you would consider important.

Threats to validity: one database doesn't represent the others; synthetic data has keys that are too clean; parallel loading, which is the hash's claimed advantage, shows only with several tasks at once. The interesting result isn't "which is faster" but from what volume and what number of joins the difference starts to matter.

# lembrar
## What is proof, what is measurement and what is choice
| Statement | What kind of support it has |
|---|---|
| The hub's keys don't depend on the order of batches | proof, for one load at a time |
| Repeating a batch already read, with the batch's date, doesn't change the satellite | proof, if the first reading was in order |
| Length before text doesn't confuse lists | proof |
| Chance collision at 128 bits is negligible | a sum, assuming uniform codes |
| The hash of a CPF without a secret comes undone in seconds | a speed measured in one study, plus a sum in this lesson |
| A bridge cut times by between 2% and 36% | one dissertation, one computer, one run |
| A hash is better than a sequence | informed opinion: no peer-reviewed study that we have found |

Gribova's literature review helps to calibrate. It gathered 14 papers and found no contradictions between them in assessing the model [@gribova2022, p. 11]. You can read that as consensus. You can also read it as a sign that few have tried to refute: the author herself notes that the model was born in industry and that papers and perspectives are few [@gribova2022, p. 12].

## Open questions and how to attack them
::: aberto How much it costs to take the vault to the star
Gribova points out that studies are missing on delivering data to the presentation layer and on the effect of that delivery on overall performance [@gribova2022, p. 12]. **Method:** measure, in a real project, the time and the amount of code between the satellite and the dimension, with a PIT, with `ASOF JOIN` and with window functions. **Data:** three months of execution records. **Threat:** a team that masters one technique runs it better. **What would change the conclusion:** if the database operator matches the PIT on repeated queries, the PIT becomes only a record of the closing date.
:::

::: aberto Finding the business key in the data
Choosing the key still depends on conversation. Can candidates be suggested from the data? **Method:** look for combinations of columns without repeats and compare them with the experts' choice. **Data:** records from sources whose key is known. **Threat:** a column with no repeats today may repeat tomorrow, and a sample doesn't prove uniqueness. **What would change the conclusion:** a low rate of false candidates on sources the method has never seen.
:::

::: aberto Erasing a person from a model that only inserts
The vault promises never to delete, and the law gives people the right to ask for deletion in certain cases [@lgpd]. Separating personal data into a satellite of its own shrinks the problem. What remains is the key in the hub, which is a hash of the document number, and the copies in PITs, bridges and backups. **Method:** list every place where a person appears, delete, and try to rebuild them. **What would change the conclusion:** showing that, without the secret and without the satellite, the remaining keys don't lead back to the person. The lesson [aula:anonimo] deals with that test.
:::

## How to carry on
Start with two short readings: AutomateDV's page on hashing [@autodvhash], to see a complete recipe in use, and chapter 2 of Snodgrass [@snodgrass2000], to separate the two times. Then read Giebler and colleagues in full [@giebler2019]: about fifteen pages of problems that only turn up in the field. To find out whether all this is worth the work in your case, go on to [aula:quandovault].
